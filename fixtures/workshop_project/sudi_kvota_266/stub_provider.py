#!/usr/bin/env python3
"""129 transport, synthetic 429 responses, parent identified independently of model."""
import json
import runpy
import sys
from http.server import ThreadingHTTPServer

plan = json.load(open(sys.argv[2]))
original_init = ThreadingHTTPServer.__init__


def initialize(server, address, handler, *args, **kwargs):
    def post(self):
        body = json.loads(self.rfile.read(int(self.headers.get('content-length') or 0)))
        model = body.get('model', '')
        # A child using the parent's selector is STILL child traffic. Filtering
        # merely by model would hide precisely the parent-rescue defect.
        user_text = []
        for message in body.get('messages', []):
            if message.get('role') != 'user':
                continue
            content = message.get('content', '')
            if isinstance(content, list):
                content = ''.join(part.get('text', '') for part in content if part.get('type') == 'text')
            user_text.extend(str(content).splitlines())
        parent = any(line in ('Run the stand.', '</system-reminder>Run the stand.') for line in user_text)
        mode = 'main' if parent else plan['models'].get(model, 'unknown')
        with open(sys.argv[3], 'a') as log:
            log.write(json.dumps({'model': model, 'parent': parent, 'status': mode,
                                  'turn': bool(body.get('tools'))}) + '\n')
        if mode in ('quota', 'quota-unknown'):
            error = {'error': {'type': 'rate_limit_error', 'code': '1310',
                     'message': '[1310][Weekly/Monthly Limit Exhausted][stub129 M129]'}}
            headers = [('retry-after-ms', '31561000'), ('retry-after', '31561')] if mode == 'quota' else []
            return self._json(429, json.dumps(error).encode(), headers)
        if mode == 'validation':
            error = {'error': {'type': 'invalid_request_error', 'message': 'invalid request [stub129 M129]'}}
            return self._json(400, json.dumps(error).encode())
        if mode == 'main':
            done = [m for m in body.get('messages', []) if m.get('role') == 'tool']
            script = plan['_main_script']
            if len(done) < len(script):
                step = script[len(done)]
                return self._tool(model, step['name'], step['args'])
            return self._text(model, 'PARENT_SAW:\n' + '\n'.join(str(m.get('content', '')) for m in done))
        if mode == 'ok':
            if any(m.get('role') == 'tool' for m in body.get('messages', [])):
                return self._text(model, 'child done')
            return self._tool(model, 'yield', {'data': {'marker': 'M129', 'model': model}})
        return self._json(404, b'{"error":{"message":"unknown synthetic model"}}')

    handler.do_POST = post
    return original_init(server, address, handler, *args, **kwargs)


ThreadingHTTPServer.__init__ = initialize
runpy.run_path(plan['_provider_base'], run_name='__main__')
