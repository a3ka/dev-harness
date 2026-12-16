#!/usr/bin/env python3
"""Capture once; replay pinned Git context without observing future live refs."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import probe
from stabs import LINKS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = ROOT / 'contracts/258-fast-track.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def load235():
    path = ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    spec = importlib.util.spec_from_file_location('context235', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ZONES = {}
    for role, path, _ in module.zone_rows(CONTRACT.read_text()):
        module.ZONES.setdefault(role, []).append(path)
    return module


def replace(text, start, end, body):
    a, rest = text.split(start, 1)
    _, b = rest.split(end, 1)
    return a + start + '\n' + body + '\n' + end + b


def generated_sections():
    norms = json.loads((HERE / 'norms.json').read_text())
    products = json.loads((HERE / 'product_paths.json').read_text())
    n = '\n\n'.join('### ' + key + '\n\n' + value for key, value in norms.items())
    p = '\n'.join('- ' + key + ' harness.project.json protectedPaths: `' + json.dumps(value, ensure_ascii=False) + '`.' for key, value in products.items())
    return n, p


def source():
    inputs = ('scripts/done_contract.sh', 'scripts/check_ci_gate.sh', 'scripts/profile_resolver.sh',
              'scripts/check_charter.sh', 'config/done_forms.json', 'scripts/judge_gate.sh',
              'scripts/check_sud_model.sh', 'scripts/pre_critic.sh', 'scripts/freeze_contract.sh',
              'scripts/check_zones.sh', 'scripts/check_contract_frozen.sh',
              'scripts/make_task.sh', 'scripts/spawn_agent.sh', 'scripts/zamok_predmeta.sh',
              'scripts/lib_agent_state.sh', 'scripts/project_workflow.sh', 'scripts/lib_closed_subject.sh',
              '.omp/extensions/spawn-guard.ts', 'config/subject-groups.json')
    records = []
    for path in inputs:
        raw = subprocess.check_output(['git', '-C', ROOT, 'show', probe.BASE + ':' + path])
        records.append({'commit': probe.BASE, 'path': path, 'sha256': hashlib.sha256(raw).hexdigest()})
    return {'inputs': records, 'cells': probe.CELLS, 'links': LINKS}


def submission():
    path = HERE / 'SDACHA.md'
    text = path.read_text().split('<!-- BEGIN I9 SUBMISSION -->', 1)[0].rstrip()
    text += '\n\n<!-- BEGIN I9 SUBMISSION -->\n## Дельта И9\n\n'
    text += ('Швы: make_task --kind task --contract, spawn_agent --author --nnn, '
             'zamok_predmeta --sudit/--osvobodit. Собственный Git/origin и mint — World161, '
             'без сетевого origin установки; профиль/trace/contextPack настоящие. '
             'Манифест: существующий TSV с card/path/blob/B/H, контроль Git до запуска. '
             'Намерение карточки и скрытый смысл проверяет reviewer, не парсер. '
             'Риск в ЦЕЛЬ предъявляется отдельно от protectedPaths. '
             'Замок превышение лимита предупреждает и пишет START как на базе, не отказывает.\\n\\n')
    text += 'Новые клетки: ' + str(len(probe.lifecycle.CELLS)) + '; новые стабы: ' + str(sum(red in probe.lifecycle.CELLS for red, _ in LINKS.values())) + '.\\n\\n'
    text += ('Проверены все три двери: явный fast, подмена декларации/версии/ветки, '
             'не-быстрый без frozen, настоящий внешний пин, START/RELEASE, '
             'живой/чужой держатель, classifier reviewer, лимит и честный сосед ниже лимита. '
             'К-03/К-07/К-09/К-10/К-14 применяются к этим же публичным дверям; '
             'стабы связаны только stabs.LINKS, не текстом контракта. '
             'Полный --model/--repo включает дельту; --i9 лишь адресный диагностический селектор.\\n\\n')
    text += ('Процессное наблюдение без номера А для main: рабочая ветка zamok на базе '
             'не требует frozen; лимит — предупреждение, а не отказ. '
             'Цена — предотвращено ложное обещание обратной совместимости в И9; '
             'источник scripts/zamok_predmeta.sh:1471–1487,1808–1811; '
             'класс конструкции — проверять фактическую полярность двери до канона. '
             'Закрыто явной границей §Существующее/И9; журнал в wip не правится.\\n')
    text += '<!-- END I9 SUBMISSION -->\n\n<!-- BEGIN I10 SUBMISSION -->\n## Дельта И10 — R-1018\n\n'
    text += ('Швы: done_contract.sh CARD REASON R, текст норм в именованных секциях ролей. '
             'Git diff(B,H) и committed ci.workflow; прямой run сверяется по argv, '
             'registry step без вызова workflow не свидетельство. '
             'Удаление/R100, код без теста, комментарий/name/echo/if:false и грязный '
             'workflow/тест предъявлены отдельно. Кавычки и изменённый rename — честные соседи. '
             'Пустой тест/нет утверждений намеренно проходят только механическую ногу; '
             'реальность сценария и FAIL: FAST_TRACK_TEST закреплены нормой reviewer.\n\n')
    text += ('Новые клетки: ' + str(len(probe.test_requirement.CELLS)) + '; новые стабы: '
             + str(sum(red in probe.test_requirement.CELLS for red, _ in LINKS.values())) + '.\n\n')
    text += ('К-03/К-07/К-09/К-10/К-12/К-14: старые клетки сохранены, '
             'положительные done-миры дополнены независимой предпосылкой теста; '
             'каноническая таблица сравнивается целым блоком внутри нормы/секции, '
             'шестой шаг, architect и проза вне нормы — адресные мутации. '
             'К-16: качество теста судит reviewer, динамический запуск не угадывается. '
             'Команды и rc — ## Двери и evidence.json, источник — verify.py.\n\n')
    text += ('Процессное наблюдение для main без номера А: активный run в committed workflow '
             'не доказывает запуск этого workflow на H; успешный чужой check-run маскировал пробел. '
             'Цена — блок Crit258b К-10; источник — workflow_dispatch-only и unrelated check на H. '
             'Класс конструкции — положительное происхождение исполнения; закрыто связкой '
             'Actions workflow/run/job/check-run/step на H. Журнал вне своей зоны не правится.\n')
    text += '<!-- END I10 SUBMISSION -->\n\n## Дельта\n\n'
    for klass in ('К-07', 'К-10'):
        text += ('- ' + klass + ' · клетка · bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh'
                 ' --model --case done-test-dispatch-unrelated · 0 · 0\n')
    text += ('\nБлок Crit258b на 513363b5ad5887e526794463839b42c831cf23da закрыт способом клетка: '
             'снятие/граница ослабили бы И10(б), статический канон/YAML-валидатор не доказывает '
             'исполнение; штатный Actions API даёт положительное свидетельство. '
             'Контрпример dispatch-unrelated и сосед dispatch-only различают текст и запуск; '
             'прямой pull_request/push, список/карта триггеров и именованный job остаются зелёными. '
             'Адресные мутации и честные соседи новых предикатов — stabs.LINKS; полный результат --stabs '
             'и независимый AST-счёт — evidence.json. ЗОНЫ не расширены; census перегенерирован; '
             'check_ci_gate переиспользован без правок. Пятишаговая таблица и запрос строки плана неизменны.\n')
    text += ('\nСамопроверка до коммита: временное allowed=triggers вместо фильтра PR/push '
             'сделало done-test-dispatch-only красной (runner rc1, SUBJECT_RC 0, '
             'TAG_BEFORE_DENIAL/REFS_CHANGED), done-test-ci-push остался зелёным rc0. '
             'Дополнительная временная замена предиката выбора чужого check на True '
             'сделала done-test-dispatch-unrelated красной с теми же rc/эффектами, '
             'done-test-ci-pull-request остался зелёным rc0. Обе правки восстановлены '
             'до штатного verify.py; воспроизводимые адресные аналоги — test-accept-dispatch '
             'и test-accept-other-check в --stabs. История правок и замеры не внесены в контракт.\n')
    text += ('\n## Дельта adversary — И1/И8\n\n'
             'Способ: клетка. Снятие/граница ослабили бы И1/И8; формат fence задаёт '
             'независимая модель, но реальный выбор ветки и утечку stderr доказывают CLI. '
             'Смешанные символы, короткий/текстовый закрывающий, CRLF и незакрытый '
             'смешанный fence предъявлены раздельно done/make. Честные эквиваленты: '
             'класс после закрытия, более длинный закрывающий, отступ/таб; '
             'одинаковые символы с классом внутри, одиночный незакрытый fence и '
             'граница первого ## сохраняют полный путь. Старые клетки не менялись.\n\n')
    text += ('Каталог: ' + str(len(probe.CELLS)) + ' клеток; '
             + str(len(LINKS)) + ' стабов. Добавлено 24 клетки и 13 стабов; '
             'production-мутанты восстанавливают boolean fence и stderr Git из resolve. '
             'Каждая различающая ветвь привязана кодом LINKS к честному соседу. '
             'Scope принимает только целую строку из закрытого алфавита, '
             'ожидания и снимки вычислены до субъекта. '
             'Полное доказательство до исправления: before_fences.py (OBJECT '
             '135798746ca5461dbdf4c52fe668be2bcbf6b39b); сырой вывод и rc в evidence, '
             'включая честные контроли, которым не предписана краснота.\n\n')
    text += ('Наблюдение процесса для main без номера А: старая модель повторяла boolean '
             'production и маскировала смешанные fence; цена — блок adversary и '
             'повтор evidence; класс — общая ошибка оракула/субъекта. Закрыто независимой '
             'моделью разделителя и адресным production-мутантом. '
             'scripts/zamer_svyazki.py lines_outside_fences имеет аналогичную boolean-схему; '
             'ОТКРЫТО, вне предмета/зоны 258, требуется отдельный предмет. '
             'Общий журнал правится только на main.\n')
    text += ('\n## Дельта reviewer — Б1/Б2/О1\n\n'
             'Способ: клетка. Снятие/граница ослабили бы И1/И2/И9; CommonMark §4.5/§5.1 '
             'задаёт fence/info и lazy-цитату, И1 — физические LF/CRLF. Модель проверяет '
             'литеральные векторы до субъекта; before_review.py исполняет прежнюю card_class '
             'из reviewer OBJECT и показывает её расхождение на каждом векторе Б1. '
             'Backtick-info, U+2028, U+001C, lazy LF/CRLF предъявлены через done и make; '
             'пустая строка после цитаты, обычный info, тильдовый info с backtick, '
             'самостоятельный класс, LF вокруг Unicode и закрывающий с тремя пробелами '
             'сохраняют честное поведение. Четыре пробела fence не закрывают.\n\n')
    text += ('Каталог: ' + str(len(probe.CELLS)) + ' клеток; ' + str(len(LINKS)) + ' стабов. '
             'Дельта reviewer: ' + str(len(probe.CELLS) - 188) + ' клеток и '
             + str(len(LINKS) - 48) + ' стабов. Прежние 188 ожиданий сохранены. '
             'Полные rc/stdout/stderr, результаты всех дверей и адресные мутации — '
             'evidence.json/evidence.txt, только из verify.py --after.\n\n')
    text += ('Б2: окружение задаётся только субъекту; построение мира, Git-оракул и '
             'compat не наследуют GIT_*. Для scope/done/make/spawn отдельные protected/safe '
             'клетки на LITERAL/GLOB/NOGLOB/ICASE. Rollback pathspec снимает обе '
             'резервирующие защиты — git_env и shell-unset; одиночное снятие маскируется '
             'оставшейся защитой. LITERAL различим на protected с same-env safe-соседом; '
             'GLOB/ICASE ломают также безопасный путь, поэтому их rollback-сосед без ENV '
             '(make/spawn различают rollback именно на safe). NOGLOB сам по себе не меняет '
             'исход: ложной красноты ему не приписано. Каждая protected-клетка дополнительно '
             'ловит production-мутант пропуска пересечения protectedPaths с same-env safe-соседом. '
             'Связи живут только в stabs.LINKS, не в frozen-контракте.\n\n'
             'before_review.py загружает шесть scripts-файлов OBJECT '
             '2b13066291e7f77cb7940d0f9e5966d249690555 в отдельную TMPDIR-копию: '
             'сравнивает точное множество красных клеток, сохраняет старые контроли '
             'и зелёность О1. О1 красит только адресный мутант {0,3}→*; '
             'before_fences.py сохраняет прежний исторический субъект и добавляет '
             'ожидания новых клеток, не меняя прежние.\n\n'
             'Процессное наблюдение для main без номера А: совпадающие line-based '
             'модель и production пропустили три класса Markdown/границ строк; цена — '
             'блок reviewer Б1 и повтор доказательства. Закрыто литеральными '
             'CommonMark-векторами и исполнением прежней модели на тех же входах. '
             'Первый --stabs дал ZHIVYH 2: тильдовый same-form сосед менял полярность '
             'под мутацией; связь исправлена на независимый честный backtick-info '
             'без backtick, сами клетки не ослаблялись. Общий журнал только main.\n')
    text += ('\nПервый полный verify дошёл до sdacha и отказал форме команды python3 -B '
             'в листе (допустим bash <файл> либо <файл>); строка исправлена на '
             'исполняемый before_review.py, дверь и её ожидания сохранены. '
             'Источник/цена: один полный повтор; класс — грамматика сдаточного листа.\n')
    return text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    parser.add_argument('--refresh-fixtures', action='store_true',
                        help='Refresh catalog/submission without touching the frozen contract')
    args = parser.parse_args()
    module = load235()
    if args.refresh_fixtures:
        (HERE / 'source.json').write_text(json.dumps(source(), ensure_ascii=False, indent=2) + '\n')
        (HERE / 'SDACHA.md').write_text(submission())
    if args.capture:
        # Preserve the accepted historical sample; only recalculate its expanded zones.
        tags = json.loads((HERE / 'context.json').read_text())['tags']
        if not tags: raise RuntimeError('EMPTY_FROZEN_SAMPLE')
        records, rows = module.census(tags)
        rows = [x.replace('только 235', 'только 258') for x in rows]
        (HERE / 'context.json').write_text(json.dumps({'tags': tags, 'records': records, 'rows': rows}, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'source.json').write_text(json.dumps(source(), ensure_ascii=False, indent=2) + '\n')
        text = replace(CONTRACT.read_text(), BEGIN, END, '\n'.join(rows))
        n, p = generated_sections()
        text = replace(text, '<!-- BEGIN NORMS -->', '<!-- END NORMS -->', n)
        text = replace(text, '<!-- BEGIN PRODUCT PATHS -->', '<!-- END PRODUCT PATHS -->', p)
        CONTRACT.write_text(text)
        (HERE / 'SDACHA.md').write_text(submission())
    saved = json.loads((HERE / 'source.json').read_text())
    current = json.loads(json.dumps(source()))
    if saved != current: raise RuntimeError('SOURCE_CATALOG_DRIFT')
    context = json.loads((HERE / 'context.json').read_text())
    records, rows = module.census(context['tags'])
    rows = [x.replace('только 235', 'только 258') for x in rows]
    if context['records'] != records or context['rows'] != rows:
        raise RuntimeError('PINNED_CONTEXT_DRIFT')
    declared = [line for line in CONTRACT.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')]
    if declared != rows or not rows: raise RuntimeError('INTERSECTION_DRIFT')
    n, p = generated_sections()
    for start, end, body in [('<!-- BEGIN NORMS -->', '<!-- END NORMS -->', n),
                             ('<!-- BEGIN PRODUCT PATHS -->', '<!-- END PRODUCT PATHS -->', p)]:
        if CONTRACT.read_text().split(start)[1].split(end)[0] != '\n' + body + '\n':
            raise RuntimeError('GENERATED_TEXT_DRIFT')
    print('FROZEN', len(context['tags']), 'INTERSECTIONS', len(rows), 'CELLS', len(probe.CELLS), 'STABS', len(LINKS))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, ValueError, OSError, subprocess.CalledProcessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
