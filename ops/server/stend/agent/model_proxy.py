#!/usr/bin/env python3
"""257 STEND-AGENT — переходник корневого пути для штатного транспорта AGENT-HOST.

Штатный транспорт AGENT-HOST принимает только HTTPS-origin с КОРНЕВЫМ путём
и сам дописывает /chat/completions; EU OpenRouter живёт под /api/v1. Этот
компонент — единственный мост между ними: слушает loopback, принимает
POST /chat/completions и отправляет POST /api/v1/chat/completions с тем же
телом байт-в-байт и теми же Authorization/Content-Type.

Компонент НЕ выпускает сертификаты, НЕ меняет доверие Node и НЕ ходит никуда,
кроме upstream, заданного оператором; TLS upstream проверяется обычной
верификацией (никакого unverified-контекста). Журнал не содержит тел
запроса/ответа, Authorization и ключей.

Публичный шов:
    python3 model_proxy.py --listen 127.0.0.1:PORT --upstream-origin ORIGIN
                           [--timeout-sec 30] [--test-http-upstream]
    python3 model_proxy.py --upstream-origin ORIGIN --describe
"""
import argparse
import http.client
import json
import math
import socket
import ssl
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

# Единственный маршрут переходаника: корневой путь транспорта -> путь
# провайдера. Любой другой путь (включая завершающий слэш) и любой query
# отклоняются БЕЗ обращения к upstream.
ROUTE_PATH = '/chat/completions'
UPSTREAM_PATH = '/api/v1/chat/completions'
# Hop-by-hop: эти заголовки не пересылаются ни в одну сторону; дополнительно
# выбрасываются все, названные в Connection (в том числе в ответе upstream).
HOP_BY_HOP = frozenset(('connection', 'keep-alive', 'proxy-authenticate',
                         'proxy-authorization', 'te', 'trailer',
                         'transfer-encoding', 'upgrade'))
# Host и Content-Length формирует HTTP-клиент/сервер: из входа их не берём.
FRAMING = frozenset(('host', 'content-length'))
# Server/Date формирует сам переходник; дублировать заголовки upstream нельзя.
GENERATED = frozenset(('server', 'date'))
# Значение по умолчанию — не меньше 30 секунд: HTTP-клиент переходаника
# обязан переживать обычный ответ провайдера.
DEFAULT_TIMEOUT_SEC = 30.0
# Слушаем только loopback IPv4: наружу порт не выставляется.
LISTEN_HOST = '127.0.0.1'


def refuse(message):
    """Отказ старта: одна строка в stderr, stdout пуст, rc ненулевой."""
    sys.stderr.write(message + '\n')
    sys.stderr.flush()
    return 2


def root_origin(value, allow_test_http):
    """Боевой upstream: HTTPS-origin без userinfo, пути, query и fragment.

    Возвращает (host, port, secure) либо None. HTTP-origin допускается
    ТОЛЬКО явным --test-http-upstream и ТОЛЬКО на 127.0.0.1 — это тестовый
    шов клеток, а не боевой маршрут.
    """
    if not isinstance(value, str) or not value:
        return None
    try:
        url = urlsplit(value)
        url.port
    except ValueError:
        return None
    if not url.hostname or url.username or url.password:
        return None
    if url.query or url.fragment or url.path not in ('', '/'):
        return None
    if url.scheme == 'https':
        return (url.hostname, url.port or 443, True)
    if allow_test_http and url.scheme == 'http' and url.hostname == LISTEN_HOST:
        return (url.hostname, url.port or 80, False)
    return None


def listen_endpoint(value):
    """Адрес прослушивания: только loopback IPv4, порт — число или 0 (ОС)."""
    if not isinstance(value, str) or ':' not in value:
        return None
    host, _, port = value.rpartition(':')
    if host != LISTEN_HOST or not port.isdigit():
        return None
    number = int(port)
    if not 0 <= number <= 65535:
        return None
    return (host, number)


def connection_names(headers):
    """Имена заголовков, названных в Connection (в любом числе заголовков)."""
    values = []
    getter = getattr(headers, 'get_all', None)
    if getter is not None:
        values = getter('Connection', []) or []
    else:
        single = headers.get('Connection')
        values = [single] if single else []
    names = set()
    for value in values:
        for part in str(value).split(','):
            name = part.strip().lower()
            if name:
                names.add(name)
    return names


def forward_headers(headers, generated=False):
    """Заголовки для пересылки: без hop-by-hop и без названных Connection."""
    blocked = set(HOP_BY_HOP) | set(FRAMING) | connection_names(headers)
    if generated:
        blocked |= set(GENERATED)
    return {key: value for key, value in headers.items() if key.lower() not in blocked}


class ProxyHandler(BaseHTTPRequestHandler):
    """Единственный маршрут переходника; тело и заголовки — байт-в-байт."""

    server_version = 'STEND-MODEL-PROXY'
    sys_version = ''
    protocol_version = 'HTTP/1.0'
    # Конечная граница чтения запроса: оборванная передача не оставляет
    # соединение висеть в потоке переходника.
    timeout = 120

    def version_string(self):
        return self.server_version

    def log_message(self, *args):
        """Штатный журнал BaseHTTPRequestHandler молчит: формат строк — наш."""

    def log_line(self, text):
        sys.stderr.write('MODEL_PROXY: ' + text + '\n')
        sys.stderr.flush()

    def read_body(self):
        """Тело запроса как есть: Content-Length или чанки, байт-в-байт."""
        encoding = (self.headers.get('Transfer-Encoding') or '').lower()
        if 'chunked' in encoding:
            return self.read_chunked()
        length = self.headers.get('Content-Length')
        if not length:
            return b''
        try:
            size = int(length)
        except ValueError:
            raise ValueError('CONTENT_LENGTH_INVALID') from None
        return self.rfile.read(size) if size > 0 else b''

    def read_chunked(self):
        """Чанковое тело: сущность собирается целиком, кадрирование — наше."""
        parts = []
        while True:
            line = self.rfile.readline(65537).strip()
            if b';' in line:
                line = line.split(b';', 1)[0]
            try:
                size = int(line, 16)
            except ValueError:
                raise ValueError('CHUNKED_INVALID') from None
            if size == 0:
                while True:
                    trailer = self.rfile.readline(65537)
                    if trailer in (b'\r\n', b'\n', b''):
                        break
                break
            parts.append(self.rfile.read(size))
            self.rfile.read(2)
        return b''.join(parts)

    def reply(self, status, body=b'', headers=None):
        """Ответ клиенту: статус, тело и заголовки — как решено выше."""
        self.send_response(status)
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD' and body:
            self.wfile.write(body)

    def dispatch(self):
        """Маршрут: точная пара путь+метод, иначе отказ без вызова upstream."""
        path, _, query = self.path.partition('?')
        try:
            body = self.read_body()
        except ValueError:
            self.reply(400)
            return
        if path != ROUTE_PATH or query:
            self.log_line('REFUSED 404')
            self.reply(404)
            return
        if self.command != 'POST':
            self.log_line('REFUSED 405')
            self.reply(405)
            return
        self.forward(body)

    def forward(self, body):
        """Запрос к upstream: тот же путь провайдера, то же тело, те же
        Authorization/Content-Type; 3xx — 502 без следования Location."""
        host, port, secure = self.server.upstream
        timeout = self.server.timeout_sec
        if secure:
            connection = http.client.HTTPSConnection(host, port, timeout=timeout,
                                                     context=ssl.create_default_context())
        else:
            connection = http.client.HTTPConnection(host, port, timeout=timeout)
        try:
            connection.request('POST', UPSTREAM_PATH, body, forward_headers(self.headers))
            response = connection.getresponse()
            status = response.status
            payload = response.read()
            if 300 <= status < 400:
                self.log_line('UPSTREAM_REDIRECT 502')
                self.reply(502)
                return
            self.log_line('UPSTREAM ' + str(status))
            self.reply(status, payload, forward_headers(response.headers, generated=True))
        except (TimeoutError, socket.timeout):
            self.log_line('UPSTREAM_TIMEOUT 504')
            self.reply(504)
        except (OSError, http.client.HTTPException):
            self.log_line('UPSTREAM_ERROR 502')
            self.reply(502)
        finally:
            connection.close()

    do_POST = do_GET = do_PUT = do_DELETE = do_PATCH = do_HEAD = do_OPTIONS = do_TRACE = dispatch
    do_CONNECT = dispatch

    def __getattr__(self, name):
        if name.startswith('do_'):
            return self.dispatch
        raise AttributeError(name)


def main(argv=None):
    """Точка входа CLI: --describe (декларация) или прослушивание loopback."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--listen', default=LISTEN_HOST + ':0')
    parser.add_argument('--upstream-origin', required=True)
    parser.add_argument('--timeout-sec', default=str(DEFAULT_TIMEOUT_SEC))
    parser.add_argument('--test-http-upstream', action='store_true')
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args(argv)
    upstream = root_origin(args.upstream_origin, args.test_http_upstream)
    if upstream is None:
        return refuse('MODEL_PROXY: UPSTREAM_ORIGIN_INVALID')
    endpoint = listen_endpoint(args.listen)
    if endpoint is None:
        return refuse('MODEL_PROXY: LISTEN_INVALID')
    try:
        timeout = float(args.timeout_sec)
    except (TypeError, ValueError):
        return refuse('MODEL_PROXY: TIMEOUT_INVALID')
    if not math.isfinite(timeout) or timeout <= 0:
        return refuse('MODEL_PROXY: TIMEOUT_INVALID')
    if args.describe:
        # Декларация: значение таймаута, которое берёт HTTP-клиент; порт не
        # занимается и сеть не трогается.
        print(json.dumps({'timeoutSec': int(timeout) if timeout.is_integer() else timeout}))
        return 0
    server = ThreadingHTTPServer(endpoint, ProxyHandler)
    server.upstream = upstream
    server.timeout_sec = timeout
    print('MODEL_PROXY: READY ' + str(server.server_port), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
