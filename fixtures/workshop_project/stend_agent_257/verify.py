#!/usr/bin/env python3
"""Sequential author doors; raw evidence is generated, never hand edited."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from probe import ALL_CASES, STABS
from cases import BUDGET_VARIANTS, CASES

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', str(HERE / 'red_stend_agent_257.sh')]
CONTRACT = 'contracts/257-stend-agent.md'
COMMANDS = [
    ('model', [*B, '--model'], 0),
    ('stabs', [*B, '--stabs'], 0),
    ('catalog', [*B, '--catalog'], 0),
    ('syntax', [*B, '--sintaksis'], 0),
    ('repo-red', [*B, '--repo', str(ROOT)], 1),
    ('installation-before', [*B, '--installation'], 1),
    ('live-without-env', [*B, '--live'], 2),
    ('context', [sys.executable, '-B', str(HERE / 'context.py')], 0),
    ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
    ('ceilings', ['bash', str(ROOT / 'scripts/check_ceilings.sh'), str(ROOT)], 0),
    ('spec', ['bash', str(ROOT / 'scripts/check_spec_ready.sh'), str(ROOT), CONTRACT], 0),
    ('grammar', ['bash', str(ROOT / 'scripts/check_provodka.sh'), '--grammar', str(ROOT), CONTRACT], 0),
    ('threat', ['bash', str(ROOT / 'scripts/check_threat_model.sh'), str(ROOT), CONTRACT], 0),
    ('precision', ['bash', str(ROOT / 'scripts/check_precision_gate.sh'), str(ROOT), CONTRACT], 0),
]
def sheet():
    """Keep the accepted class map; regenerate the delta from the executable catalog."""
    path = HERE / 'SDACHA.md'
    document = path.read_text()
    base = document.split('\n## Дельта R-1017\n', 1)[0].rstrip()
    b4 = '\n## Дельта B4 — интерфейс для implementer257\n'
    appendix = b4 + document.split(b4, 1)[1] if b4 in document else ''
    budget_cells = [name for name in CASES if name.startswith('budget-')]
    budget_stabs = [name for name in STABS if name.startswith('budget-')]
    path.write_text(base + '\n\n## Дельта R-1017\n\n'
        'Сгенерировано verify.py --sheet из cases.py/probe.py, не ручной перечень.\n\n'
        f'Всего клеток: {len(ALL_CASES)}; стабов: {len(STABS)}. '
        f'Добавлено бюджетных клеток: {len(budget_cells)}; стабов: {len(budget_stabs)}. '
        f'Неконформных вариантов политики: {len(BUDGET_VARIANTS)}, каждый на prepare/probe/live. '
        'Полные имена, rc и адресные привязки — --catalog и evidence-b4.txt (прежнее evidence.txt историческое).\n\n'
        'Поля llmPolicy: version, scope, inputTokens, outputTokens, attemptUsd, dailyUsd, syntheticOnly. '
        'Честный верхний сосед 8192/512/0.01/2 и нижний 4096/256/0.005/1; '
        'standLlmPolicy профиля и AGENT_STAND_LLM_POLICY_JSON Compose совпадают с входом. '
        'Отказы до любого процесса/HTTP; live наблюдает одну отправку синтетического turn, не ledger OpenRouter. '
        'Внешний host резервирует не более $0.01 на попытку; оператор/консультант подтверждает '
        'жёсткий суточный лимит $2 scope STEND-CHAT/version 1 и по возможности лимит ключа. '
        'Без этих предпосылок live/enable запрещён. Приватность прежних клеток не ослаблена.\n\n'
        'Дверь потолков включена в verify.py. Раздел незаполненных требований имеет только строки списка, '
        'без пустой строки после заголовка; раздел последний, следующего заголовка нет.\n\n'
        'Рефлексия дельты для main без номера журнала: принятая авторская пачка не включала '
        'check_ceilings в scoped evidence; грамматика последнего раздела оказалась непроверенной. '
        'Закрыто добавлением штатной двери в verify.py, не изменением её грамматики.\n' + appendix)
    print('SHEET_CELLS', len(ALL_CASES), 'BUDGET_CELLS', len(budget_cells),
          'STABS', len(STABS), 'BUDGET_STABS', len(budget_stabs))
    return 0



def main():
    if sys.argv[1:2] == ['--b4']:
        from verify_b4 import main as b4_main
        return b4_main(sys.argv[2:])
    if sys.argv[1:] == ['--sheet']:
        return sheet()
    sdacha = sys.argv[1:] == ['--sdacha']
    if sys.argv[1:] and not sdacha:
        raise SystemExit('usage: verify.py [--sdacha|--b4 [--before-implementation]]')
    commands = [('sdacha', ['bash', str(ROOT / 'scripts/check_sdacha.sh'), str(ROOT), CONTRACT, '--run'], 0)] if sdacha else COMMANDS
    evidence = HERE / ('evidence-sdacha.txt' if sdacha else 'evidence.txt')
    failures = 0
    with evidence.open('w') as stream:
        for name, command, expected in commands:
            # Every heavy command has a fresh TMPDIR outside /home/harness.
            env = dict(os.environ, TMPDIR=tempfile.mkdtemp(prefix='agent257-check-', dir='/tmp'),
                       PYTHONDONTWRITEBYTECODE='1')
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=1800)
            stream.write('DOOR ' + name + '\nCOMMAND ' + ' '.join(command) + '\n')
            stream.write('STDOUT\n' + result.stdout + '\nSTDERR\n' + result.stderr + '\n')
            stream.write('RC ' + str(result.returncode) + ' EXPECTED ' + str(expected) + '\n\n')
            stream.flush()
            valid = result.returncode == expected
            if name == 'repo-red':
                rows = [line.split() for line in result.stdout.splitlines() if line.startswith('CELL ')]
                reds = {row[1] for row in rows if row[2:] == ['RED', 'SUBJECT_MISSING']}
                valid &= len(rows) == len(ALL_CASES) and reds == set(ALL_CASES)
                stream.write('EXACT_RED ' + repr(sorted(reds)) + '\n')
                print('EXACT_RED', len(reds), 'EXPECTED', len(ALL_CASES), flush=True)
            if name == 'stabs':
                rows = [line.split() for line in result.stdout.splitlines() if line.startswith('STAB ')]
                valid &= (len(rows) == len(STABS) and {row[1] for row in rows} == set(STABS) and
                          all(row[2:] == ['NAMED_RED', 'True', 'HONEST_NEIGHBOR', 'True'] for row in rows))
            if name == 'live-without-env':
                valid &= result.stdout == 'NOT_RUN: NEEDS_ENV: AGENT_ENV\n' and result.stderr == ''
            failures += not valid
            print('DOOR', name, 'RC', result.returncode, 'EXPECTED', expected, 'MATCH', bool(valid), flush=True)
        stream.write('AUTHOR_CHECK_FAILURES ' + str(failures) + '\n')
    print('AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
