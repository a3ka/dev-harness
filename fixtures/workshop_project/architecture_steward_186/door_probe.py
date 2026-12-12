#!/usr/bin/env python3
"""Isolated Git worlds: real baseline diff, fake GitHub network, observed merge argv.

252 (контракт 252, шаги 2–3 двери L1): дверь судит НЕ GitHub-identity, а ТРИ
АКТОРА по реальной трассе — session-id автора ветки, session-id критика и
session-id сливающего оркестратора попарно различны — и ЗАКОММИЧЕННЫЙ в харнессе
accept критика на ТОЧНОМ head PR: blob `verdicts/critic/architecture-<PR>-<head>.md`
читается из полного `--evidence-ref`, предка И HEAD харнесса, И его
`refs/remotes/origin/main`. GitHub-review и список логинов критика — не
источники допуска: станция может иметь ОДИН аккаунт, и тогда «разные
GitHub-identity» недостижимо.

Клетки Н-1/Н-2/Н-3 (вердикт Adv186Impl) перенесены в грамматику 252: чужое
имя поля / симлинк с чужим соседним реестром / алиас-цикл назначения — честная
дверь отказывает без слияния; стабы wrong_field, symlink_cwd_registry,
alias_terminal (и привязки тех же мутаций ко вторым входам) ловятся каждая своим
входом (Н-39).

Контроль и субъект исполняются из изолированной install-копии рядом с реестром
(tmp/harness/control.py, tmp/harness/scripts/merge_architecture_pr.sh); живой
реестр харнесса батареей не читается, перестановки реестра правки кода не
требуют.
"""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

# Контроль двери 186 в грамматике 252: блок шагов 2–3 подменяется целиком, а
# шапка файла обновляется — иначе контроль описывал бы снятую дверь.
CONTROL_HEADER_252 = '''#!/usr/bin/env python3
"""Toy reference for the public L1 merge-door contract, not production implementation.

252 (контракт 252, шаги 2–3): дверь L1 судит НЕ GitHub-identity, а ТРИ АКТОРА
по реальной трассе — session-id автора ветки, session-id критика и session-id
сливающего оркестратора попарно различны — и ЗАКОММИЧЕННЫЙ в харнессе accept
критика на ТОЧНОМ head PR: blob `verdicts/critic/architecture-<PR>-<head>.md`
читается из полного `--evidence-ref`, предка И HEAD харнесса, И его
`refs/remotes/origin/main`. GitHub-review и список логинов критика — не
источники допуска: станция может иметь ОДИН аккаунт.

Остальные шаги двери (ровно один COMPLIOR-<NNN>, check-runs всех страниц с
зелёным architecture от github-actions, checkout ровно на head и чистый, baseline
PASS с разбором L2/L3, ровно один `gh pr merge --merge --match-head-commit`) —
прежние, без ослабления.
"""
'''

CONTROL_BLOCK_START = "    operator = json.loads(call(['gh', 'api', 'user'], project))['login']\n"
CONTROL_BLOCK_END = "    if not accepted:\n        return fail('NO_CRITIC_ACCEPT_ON_HEAD')\n"
CONTROL_ID_START = ("    if len(re.findall(r'\\bCOMPLIOR-[0-9]+\\b', pr['title'])) != 1:\n"
                    "        return fail('NO_COMPLIOR_ID')\n")
CONTROL_ARGS_START = "    project, number = Path(sys.argv[1]), sys.argv[2]\n"
CONTROL_ARGS_BLOCK = """    project, number = Path(sys.argv[1]), sys.argv[2]
    if not re.fullmatch(r'[1-9][0-9]*', number):
        return fail('EVIDENCE_ARGUMENT_INVALID')
"""
CONTROL_ID_BLOCK = """    work_items = re.findall(r'\\bCOMPLIOR-[0-9]+\\b', pr['title'])
    item = work_items[0] if work_items else ''
    if len(work_items) != 1:
        return fail('NO_COMPLIOR_ID')
"""

CONTROL_ACTORS_252 = r'''    # ── Шаги 2–3 (контракт 252): три актора по трассе и закоммиченный accept ──
    keys = ('--evidence-ref', '--verdict', '--author-session', '--critic-session', '--merger-session')
    options = sys.argv[3:]
    if len(options) != 10 or tuple(options[::2]) != keys:
        return fail('EVIDENCE_ARGUMENT_INVALID')
    evidence_ref, verdict, author_session, critic_session, merger_session = options[1::2]
    if not re.fullmatch(r'[0-9a-f]{40}', evidence_ref):
        return fail('EVIDENCE_ARGUMENT_INVALID')
    if not re.fullmatch(r'verdicts/critic/architecture-[1-9][0-9]*-[0-9a-f]{40}\.md', verdict):
        return fail('EVIDENCE_ARGUMENT_INVALID')
    if any(not re.fullmatch(r'[A-Za-z0-9._-]+', s)
           for s in (author_session, critic_session, merger_session)):
        return fail('EVIDENCE_ARGUMENT_INVALID')
    harness = REGISTRY.resolve().parent.parent

    def git_evidence(*args):
        result = subprocess.run(['git', '-C', str(harness), *args],
                                capture_output=True, text=True)
        return result.stdout if result.returncode == 0 else None

    admitted = True
    for ref in ('HEAD', 'refs/remotes/origin/main'):
        probe = subprocess.run(['git', '-C', str(harness), 'merge-base', '--is-ancestor',
                                evidence_ref, ref], capture_output=True, text=True)
        if probe.returncode != 0:
            admitted = False
    if not admitted:
        return fail('EVIDENCE_REF_NOT_AUTHORIZED')
    raw = git_evidence('show', evidence_ref + ':' + verdict)
    if raw is None:
        return fail('NO_COMMITTED_CRITIC_VERDICT')
    entry_text = git_evidence('ls-tree', evidence_ref, '--', verdict)
    if entry_text is None:
        return fail('NO_COMMITTED_CRITIC_VERDICT')
    entry = entry_text.split()
    if not entry or entry[0] != '100644':
        return fail('NO_COMMITTED_CRITIC_VERDICT')
    lines = raw.split('\n')
    if len(lines) < 7 or lines[6] != '':
        return fail('CRITIC_VERDICT_INVALID')
    if lines[0] != 'accept':
        return fail('NO_CRITIC_ACCEPT_ON_HEAD')
    if not lines[1].startswith('OBJECT='):
        return fail('CRITIC_VERDICT_INVALID')
    evidence_object = lines[1][7:]
    if evidence_object != sha:
        return fail('VERDICT_OBJECT_MISMATCH')
    if lines[2:5] != ['REPOSITORY=' + repo, 'PR=' + number, 'AUTHOR_SESSION=' + author_session]:
        return fail('VERDICT_BINDING_MISMATCH')
    if verdict != 'verdicts/critic/architecture-' + number + '-' + sha + '.md':
        return fail('VERDICT_BINDING_MISMATCH')
    reserved = ('OBJECT=', 'REPOSITORY=', 'PR=', 'AUTHOR_SESSION=', 'СУД: ')
    if any(line.startswith(reserved) for line in lines[7:]):
        return fail('CRITIC_VERDICT_INVALID')
    if not lines[5].startswith('СУД: '):
        return fail('CRITIC_VERDICT_INVALID')
    pairs = [part.lstrip(' \t').partition('=') for part in lines[5][5:].split(';')]
    names = ('repo', 'предмет', 'фаза', 'роль', 'вызов', 'модель-план',
             'предыдущий', 'исключение', 'сессия', 'модель-факт', 'SHA')
    fields = {name: value for name, _, value in pairs}
    fields = {name: fields.get(name, '') for name in names}
    if len(pairs) != len(names) or {p[0] for p in pairs} != set(names) or any(p[1] != '=' for p in pairs) or fields['SHA'] != sha:
        return fail('CRITIC_VERDICT_INVALID')
    if (fields['repo'] != repo
            or fields['предмет'] != item
            or fields['фаза'] != 'L1' or fields['роль'] != 'critic'
            or not re.fullmatch(r'[1-9][0-9]*/[1-9][0-9]*', fields['вызов'] or '')
            or fields['сессия'] != critic_session
            or not re.fullmatch(r'(?:нет|verdicts/critic/[A-Za-z0-9._-]+\.md)', fields['предыдущий'] or '')
            or not re.fullmatch(r'(?:нет|SANKCIJA-[A-Za-z0-9._-]+)', fields['исключение'] or '')):
        return fail('CRITIC_VERDICT_INVALID')
    if fields['модель-факт'] != critic_model:
        return fail('CRITIC_MODEL_MISMATCH')
    if fields['модель-план'] != critic_model:
        return fail('CRITIC_MODEL_MISMATCH')
    if len({author_session, critic_session, merger_session}) != 3:
        return fail('ACTORS_NOT_INDEPENDENT')
    import tempfile
    for session, roles in ((author_session, ('architect', 'architecture-steward')),
                           (critic_session, ('critic',)), (merger_session, ('orchestrator',))):
        trace = subprocess.run(['bash', str(harness / 'scripts/models_actual.sh'),
                                '--tsv', '--bind', '--session', session],
                               capture_output=True, text=True)
        if trace.returncode:
            raise RuntimeError('models_actual unavailable')
        rows = [tuple(line.split('\t')) for line in trace.stdout.splitlines()]
        if not rows or any(len(row) != 5 for row in rows):
            raise RuntimeError('models_actual malformed')
        for row in rows:
            role = row[0]
            model = critic_model if session == critic_session else row[1]
            if role not in roles:
                return fail('ACTOR_TRACE_MISMATCH')
            expected_object = sha if session == critic_session else row[4]
            if expected_object != '-' and not re.fullmatch(r'[0-9a-f]{40}', expected_object):
                return fail('ACTOR_TRACE_MISMATCH')
            if row != (role, model, 'allowed', session, expected_object):
                return fail('ACTOR_TRACE_MISMATCH')
        if session == critic_session:
            with tempfile.TemporaryDirectory() as directory:
                trace_path = Path(directory) / 'trace.tsv'
                trace_path.write_text(trace.stdout, encoding='utf-8')
                gate = subprocess.run(['bash', str(harness / 'scripts/check_sud_model.sh'),
                                       '--verdict', 'critic', '--trace', str(trace_path),
                                       '--object', sha, '--session', critic_session,
                                       '--root', str(harness)], capture_output=True, text=True)
            if gate.returncode == 2:
                raise RuntimeError('check_sud_model unavailable')
            if gate.returncode:
                return fail('CRITIC_TRACE_REJECTED')
'''

HERE = Path(__file__).resolve().parent
DEFAULT_REPO = HERE.parents[2]
REPO = 'a3ka/CompliorOS-architecture'

FAKE_GH = '''#!/usr/bin/env python3
import json, os, pathlib, subprocess, sys
state = json.loads(pathlib.Path(os.environ['TOY_STATE']).read_text())
args = sys.argv[1:]
if args[:2] == ['pr', 'view']:
    print(json.dumps(state['pr']))
elif args == ['api', 'user']:
    # 252: GitHub-identity сливающего больше не источник допуска — дверь не
    # спрашивает логин оператора вовсе. Запрос = регресс к старой двери.
    print('unexpected gh: operator identity is not consulted by the 252 door', file=sys.stderr)
    sys.exit(43)
elif args[:2] == ['api', 'repos/a3ka/CompliorOS-architecture/pulls/42/reviews']:
    # 252: маршрут GitHub-review удалён; accept приходит закоммиченным вердиктом.
    print('unexpected gh: GitHub-review route was removed by contract 252', file=sys.stderr)
    sys.exit(43)
elif args[0] == 'api' and ('repos/a3ka/CompliorOS-architecture/commits/' + state['pr']['headRefOid'] + '/check-runs') in args[1:]:
    pages = state.get('check_pages')
    if pages and '--paginate' in args:
        for page in pages:
            print(json.dumps(page))
    elif pages:
        print(json.dumps(pages[0]))
    else:
        print(json.dumps({'check_runs': state['checks']}))
elif args[:2] == ['pr', 'merge']:
    import subprocess
    sha = state['pr']['headRefOid']
    if '--match-head-commit' in args and args[args.index('--match-head-commit') + 1] != sha:
        sys.exit(41)
    subprocess.run(['git', 'switch', '-q', 'main'], check=True)
    subprocess.run(['git', '-c', 'user.name=station-orchestrator',
                    '-c', 'user.email=station@dev-harness.local',
                    'merge', '-q', '--no-ff', 'pr-42', '-m', 'Merge toy architecture PR'],
                   check=True)
    pathlib.Path(os.environ['TOY_MERGE_LOG']).write_text(json.dumps(args))
else:
    print('unexpected gh: ' + repr(args), file=sys.stderr)
    sys.exit(43)
'''
FAKE_NPM = '''#!/usr/bin/env python3
import json, pathlib, sys
from pathlib import Path
args = sys.argv[1:]
if args != ['run', 'check', '--', '--base', 'governance/baseline/approved.json', '--report']:
    print('unexpected npm: ' + repr(args), file=sys.stderr)
    sys.exit(43)
base = json.loads(Path('governance/baseline/approved.json').read_text())
current = json.loads(Path('governance/current.json').read_text())
mismatches = [key for key in sorted(set(base) | set(current)) if base.get(key) != current.get(key)]
print(json.dumps({'baselineStatus': 'PASS' if not mismatches else 'FAIL',
                  'findings': [{'code': 'BASELINE_MISMATCH', 'section': section}
                               for section in mismatches],
                  'contractReadiness': {'incompatibleContracts': []}}))
sys.exit(2)
'''


TOY_MODELS = {'glm': 'zai/glm-5.3', 'gpt-terra': 'openai-codex/gpt-6.1-terra',
              'gpt-sol': 'openai-codex/gpt-6.1-sol', 'gpt-astra': 'openai-codex/gpt-6-astra',
              'gpt-luna': 'openai-codex/gpt-6-luna',
              # клетки ослабления сравнения (вердикт Crit186V2, UM-2/UM-3):
              # иная модель ТОГО ЖЕ семейства zai и «ядро»-подстрока полной
              # строки glm — значения toy-реестра, живой реестр не читается
              'glm-prev': 'zai/glm-4.6', 'glm-core': 'zai/glm'}


def toy_registry(model_alias='@glm', fallback_alias='@gpt-terra'):
    """Toy установочный реестр харнесса двери (186 v+1): ожидаемая модель
    критика — назначение роли critic; значения — фиксированные toy-данные,
    не живой реестр. Первый тир словаря — НЕ тир critic: стаб «первый тир
    вместо назначения роли» обязан разрешаться в ЧУЖУЮ модель, чтобы быть
    различимым на своём входе (Н-39)."""
    return {
        'roles': {'critic': 'critic-main', 'architecture-steward': 'steward-arch'},
        'tiers': {
            'steward-arch': {'model': '@gpt-sol', 'fallback': '@gpt-astra'},
            'critic-main': {'model': model_alias, 'fallback': fallback_alias},
        },
        'models': dict(TOY_MODELS),
    }


def resolve_critic(registry):
    tier = registry['tiers'][registry['roles']['critic']]
    return registry['models'][tier['model'][1:]]


def call(argv, cwd, env=None):
    return subprocess.run(argv, cwd=cwd, env=env, text=True, capture_output=True)


def write(root, name, data):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding='utf-8')
    return path


def git(root, *args):
    result = call(['git', '-C', str(root), *args], root)
    if result.returncode:
        raise RuntimeError('git ' + ' '.join(args) + ': ' + result.stderr)
    return result.stdout.strip()


def commit(root, message, author='architect'):
    git(root, 'add', '-A')
    git(root, '-c', 'user.name=' + author, '-c', 'user.email=' + author + '@dev-harness.local',
        'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD')


def trace_text(role, model, obj):
    """Синтетическая трасса сессии в формате models_actual --tsv --bind."""
    events = [
        {'type': 'message', 'message': {'role': 'user',
                                        'content': [{'type': 'text', 'text': 'OBJECT=' + obj}]}},
        {'agent': role},
        {'type': 'model_change', 'model': model, 'resolvedModelIsFallback': False},
    ]
    return '\n'.join(json.dumps(event, separators=(',', ':')) for event in events) + '\n'


def sud_fields(plan, fact, critic_session, head, item='COMPLIOR-186'):
    """Замкнутый набор полей строки СУД (контракт 252 §Интерфейс)."""
    return [('repo', REPO), ('предмет', item), ('фаза', 'L1'), ('роль', 'critic'),
            ('вызов', '1/2'), ('модель-план', plan), ('предыдущий', 'нет'),
            ('исключение', 'нет'), ('сессия', critic_session), ('модель-факт', fact),
            ('SHA', head)]


def verdict_text(head, author_session, critic_session, fields, status='accept',
                 object_sha=None, pr_number='42', repository=REPO, separator='; '):
    header = [status, 'OBJECT=' + (head if object_sha is None else object_sha),
              'REPOSITORY=' + repository, 'PR=' + pr_number,
              'AUTHOR_SESSION=' + author_session]
    sud = 'СУД: ' + separator.join(name + '=' + value for name, value in fields)
    return '\n'.join(header + [sud, '', 'Объяснение суда.', ''])


def world(tmp, case, source):
    root = tmp / 'CompliorOS-architecture'
    root.mkdir()
    check = call(['git', 'init', '-q', '-b', 'main'], root)
    if check.returncode:
        raise RuntimeError(check.stderr)
    base = {'moduleBoundaries': {'api': ['identity']}, 'resources': {'identity': 'owner'}}
    current = json.loads(json.dumps(base))
    write(root, 'governance/baseline/approved.json', json.dumps(base))
    write(root, 'governance/current.json', json.dumps(current))
    write(root, 'package.json', json.dumps({'scripts': {'check': 'node tooling/checks/cli.js check'}}))
    check = call(['git', 'add', '.'], root)
    if check.returncode:
        raise RuntimeError(check.stderr)
    check = call(['git', '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                  'commit', '-qm', 'toy baseline'], root)
    if check.returncode:
        raise RuntimeError(check.stderr)
    check = call(['git', 'switch', '-q', '-c', 'pr-42'], root)
    if check.returncode:
        raise RuntimeError(check.stderr)
    # Б-1 (ревьюер 186 вызов 1): содержание PR наследуется из базового мира,
    # состояние checkout задаётся отдельным классом миров ниже.
    content = case
    if case == 'checkout_main_l2':
        content = 'l2_without_owner'
    if case in ('checkout_main_l3', 'dirty_baseline_swap_l3'):
        content = 'l3_without_owner'
    if content == 'l2_without_owner':
        current['moduleBoundaries']['api'].append('new-api')
    if content == 'l3_without_owner':
        current['resources']['identity'] = 'public'
    write(root, 'governance/current.json', json.dumps(current))
    write(root, 'architecture/description.md', 'L1 corrected relationship\n')
    check = call(['git', 'add', '.'], root)
    if check.returncode:
        raise RuntimeError(check.stderr)
    check = call(['git', '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                  'commit', '-qm', 'arch(L1): correct model'], root)
    if check.returncode:
        raise RuntimeError(check.stderr)
    sha = call(['git', 'rev-parse', 'HEAD'], root).stdout.strip()
    # 186 v+1: факт суда строится из разрешения назначения роли critic в
    # toy-реестре В ПАМЯТИ до вызова субъекта (правило 8); значения реестра —
    # фиксированные toy-данные, живой реестр харнесса не читается.
    variant = ('@glm', '@gpt-terra')
    if case in ('registry_terra', 'accept_fact_glm'):
        variant = ('@gpt-terra', '@gpt-sol')
    if case == 'registry_sol':
        variant = ('@gpt-sol', '@gpt-astra')
    if case == 'accept_fact_fallback':
        # назначена основная модель тира (terra), факт — его РАЗРЕШЁННЫЙ
        # fallback (glm): ослабление «принимает {основная, fallback}»
        # обязано быть красным (UM-1 вердикта Crit186V2)
        variant = ('@gpt-terra', '@glm')
    if case == 'accept_fact_same_family':
        # факт — иная модель ТОГО ЖЕ семейства (тот же префикс до «/»)
        # после ротации версии: ловит сравнение по семейству (UM-2)
        variant = ('@glm-prev', '@gpt-terra')
    if case == 'accept_fact_superstring':
        # назначенная — собственная подстрока факта: ловит ослабление
        # «назначенная содержится в факте» (UM-3)
        variant = ('@glm-core', '@gpt-terra')
    registry = toy_registry(*variant)
    if case == 'registry_fallback_change':
        registry['tiers']['critic-main']['fallback'] = '@gpt-luna'
    if case == 'registry_no_critic_role':
        del registry['roles']['critic']
    if case == 'registry_no_tier':
        registry['roles']['critic'] = 'critic-ghost'
    if case == 'registry_alias_unresolvable':
        registry['tiers']['critic-main']['model'] = '@ghost'
    if case == 'registry_model_empty':
        registry['models']['glm'] = ''
    if case in ('alias_cycle_honest_fact', 'alias_cycle_fact_alias'):
        # Н-3 (Adv186Impl): алиас-цикл models.glm='@glm' — назначение
        # неразрешимо: CRITIC_MODEL_UNRESOLVED rc 1, слияния нет
        registry['models']['glm'] = '@glm'
    if case == 'alias_other_family_control':
        # Н-3 контроль: ЧУЖАЯ семья с алиасом не ломает честное разрешение
        # назначения critic — законное слияние
        registry['models']['gpt-terra'] = '@gpt-sol'
    broken_registry = case in ('registry_no_critic_role', 'registry_no_tier',
                               'registry_alias_unresolvable', 'registry_model_empty')
    fact = TOY_MODELS['glm'] if broken_registry else resolve_critic(registry)
    if case == 'accept_fact_glm':
        # назначена Terra, факт GLM: подмена факта красна В ОБЕ стороны,
        # не «любая не-GLM»
        fact = TOY_MODELS['glm']
    if case == 'accept_fact_foreign':
        # факт — модель ЧУЖОГО семейства (openai-codex при назначенной zai),
        # имя — по семантике входа, не по истории
        fact = 'openai-codex/gpt-6-sol'
    if case == 'alias_cycle_honest_fact':
        # Н-3: факт — честная полная строка glm при неразрешимом назначении:
        # отказ обязан называться CRITIC_MODEL_UNRESOLVED, а не «факт не совпал»
        fact = TOY_MODELS['glm']
    if case == 'accept_fact_fallback':
        # факт = fallback тира из toy-реестра В ПАМЯТИ (правило 8), не литерал
        fact = registry['models'][registry['tiers']['critic-main']['fallback'][1:]]
    if case in ('accept_fact_same_family', 'accept_fact_superstring'):
        # факт — полная строка glm: иная версия того же семейства zai и
        # надстройка над назначенной-подстрокой; литерал = старый пин 186/1,
        # старая GLM-дверь сливает → клетка честно красна на --repo .
        fact = TOY_MODELS['glm']
    if case == 'accept_fact_padded':
        # факт отличается от назначенной ТОЛЬКО формой записи: пробелы/табы
        # вокруг значения при назначенной без них — блокирующая находка
        # вердикта Crit186V2b, вход (а); ловит ослабление strip() значения
        fact = ' \t' + fact + ' \t'
    if case == 'accept_fact_padded_lead_space':
        # Арбитраж 186-1 РЕШЕНИЕ 2: чистый ОДНОСТОРОННИЙ экземпляр — ведущий
        # ПРОБЕЛ; двусторонний смешанный вход не различает lstrip и
        # удаление только пробела — четыре чистых экземпляра различают
        fact = ' ' + fact
    if case == 'accept_fact_padded_lead_tab':
        # чистый односторонний экземпляр — ведущий ТАБ; ловит lstrip('\t')
        fact = '\t' + fact
    if case == 'accept_fact_padded_tail_space':
        # чистый односторонний экземпляр — хвостовой ПРОБЕЛ; ловит rstrip(' ')
        fact = fact + ' '
    if case == 'accept_fact_padded_tail_tab':
        # чистый односторонний экземпляр — хвостовой ТАБ; ловит rstrip('\t')
        fact = fact + '\t'
    if case == 'accept_fact_fullwidth':
        # NFKC-эквивалент назначенной, не равный байтово: полноширинная
        # запись (вход (б)); ловит сравнение после Unicode-нормализации
        fact = 'ｚａｉ／ｇｌｍ－５．３'
    if case == 'accept_fact_bare':
        # bare-форма без префикса провайдера при назначенной с префиксом
        # (вход (в); норма 173 «zai/glm-5.3 ≡ glm-5.3» для check_sud_model.sh
        # на дверь НЕ переносится); ловит префикс-эквивалентность
        fact = fact.rsplit('/', 1)[-1]
    if case == 'accept_fact_suffixed':
        # надстройка СПЕРЕДИ: факт кончается на назначенную (совет
        # вердикта Crit186V2b, NM_endswith); ловит суффиксное сравнение
        fact = 'evil-' + fact
    if case == 'model_empty_value':
        # пустое значение поля — не назначение: отказ обязателен
        fact = ''
    if case == 'model_case_distorted':
        # значение, отличающееся только регистром: сравнение литерально
        fact = fact.upper()
    if case in ('symlink_foreign_registry', 'own_tree_foreign_neighbor'):
        # Н-2 (Adv186Impl): рядом с дверью ЧУЖОЕ дерево с чужим реестром
        # (назначение terra); факт — назначение ЧУЖОГО реестра. Честная дверь
        # канонизирует путь скрипта и читает реестр СВОЕГО дерева (glm) —
        # отказ; стаб без канонизации читает реестр каталога ссылки — слияние.
        foreign = toy_registry('@gpt-terra')
        write(tmp, 'other/config/agent_models.json',
              json.dumps(foreign, ensure_ascii=False, indent=2) + '\n')
        fact = resolve_critic(foreign)

    # ── установка харнесса двери: реестр, инструменты трассы, сессии, вердикт ──
    harness = tmp / 'harness'
    harness.mkdir()
    git(harness, 'init', '-q', '-b', 'main')
    for name in ('scripts/models_actual.sh', 'scripts/check_sud_model.sh', 'scripts/roles.ts'):
        write(harness, name, (source / name).read_text(encoding='utf-8'))
    if case == 'registry_missing':
        pass
    elif case == 'registry_invalid_json':
        write(harness, 'config/agent_models.json', 'NOT-JSON {roles: critic-main')
    else:
        write(harness, 'config/agent_models.json', json.dumps(registry, ensure_ascii=False, indent=2) + '\n')
    # Три актора по ТРАССЕ: автор ветки, критик, сливающий оркестратор.
    sessions = ['Author186', 'Critic186', 'Merger186']
    if case == 'author_merger':
        sessions[2] = sessions[0]
    if case == 'accept_author':
        sessions[1] = sessions[0]
    a, c, m = sessions
    author_role = 'architecture-steward' if case == 'steward_author' else 'architect'
    assigned = TOY_MODELS['glm'] if broken_registry else resolve_critic(registry)
    for session, role, obj in ((a, author_role, '-'), (c, 'critic', sha), (m, 'orchestrator', '-')):
        write(tmp / 'sessions', session + '.jsonl', trace_text(role, assigned, obj))
    if case == 'trace_author_denied':
        path = tmp / 'sessions' / (a + '.jsonl')
        path.write_text(path.read_text(encoding='utf-8')
                        .replace('"resolvedModelIsFallback":false', '"resolvedModelIsFallback":true'),
                        encoding='utf-8')
    if case == 'trace_critic_foreign_model':
        path = tmp / 'sessions' / (c + '.jsonl')
        path.write_text(path.read_text(encoding='utf-8').replace(fact, TOY_MODELS['gpt-sol']),
                        encoding='utf-8')
    if case == 'trace_critic_wrong_role':
        path = tmp / 'sessions' / (c + '.jsonl')
        path.write_text(path.read_text(encoding='utf-8').replace('"agent":"critic"', '"agent":"architect"'),
                        encoding='utf-8')
    if case == 'trace_other_head':
        path = tmp / 'sessions' / (c + '.jsonl')
        path.write_text(path.read_text(encoding='utf-8').replace(sha, '0' * 40), encoding='utf-8')
    if case == 'trace_missing':
        (tmp / 'sessions' / (c + '.jsonl')).unlink()
    commit(harness, 'installation')
    # Вердикт критика — ЗАКОММИЧЕН в харнессе на точном head PR.
    fields = sud_fields(assigned, fact, c, sha)
    status = 'accept'
    object_sha = None
    separator = '; '
    if case == 'no_accept':
        status = 'FAIL'
    if case == 'review_not_approved':
        status = 'ESCALATE'
    if case == 'accept_case':
        status = 'Accept'
    if case == 'accept_trailing_space':
        status = 'accept '
    if case == 'accept_not_first':
        status = 'напоминание: слить после приёмки'
    if case == 'accept_other_head':
        object_sha = git(root, 'rev-parse', 'main')
    if case == 'model_second_field':
        fields.insert(-1, ('модель-факт', fact))
    if case == 'field_renamed_foreign':
        # Н-1 (Adv186Impl): подстрока `модель-факт=` внутри ЧУЖОГО имени поля —
        # переименованное поле поля НЕ несёт, слияния нет
        fields = [('ложная-модель-факт' if name == 'модель-факт' else name, value)
                  for name, value in fields]
    if case == 'field_inside_other_name':
        # Н-1: имя поля — ЗНАЧЕНИЕ чужого поля (реальная грамматика СУД:
        # `замечание=модель-факт=…`): левая граница не начало строки и не `;`
        fields = [('замечание=модель-факт' if name == 'модель-факт' else name, value)
                  for name, value in fields]
    if case == 'field_after_separator_spaces':
        # Н-1 контроль: поле после `;` с ПРОБЕЛАМИ — законная левая граница
        # («; с опциональными пробелами»), честная дверь сливает: фикс имени
        # поля не запирает разделитель намертво
        separator = ';   '
    if case == 'sud_no_sha':
        fields = [(name, value) for name, value in fields if name != 'SHA']
    if case == 'sud_foreign_sha':
        fields = [(name, git(root, 'rev-parse', 'main') if name == 'SHA' else value)
                  for name, value in fields]
    if case == 'plan_foreign':
        fields = [(name, TOY_MODELS['gpt-sol'] if name == 'модель-план' else value)
                  for name, value in fields]
    verdict = verdict_text(sha, a, c, fields, status=status, object_sha=object_sha,
                           pr_number='43' if case == 'wrong_pr_binding' else '42',
                           separator=separator)
    verdict_path = 'verdicts/critic/architecture-42-' + sha + '.md'
    if case == 'worktree_repair':
        # Коммит несёт FAIL, рабочее дерево — accept: честная дверь читает
        # КОММИТ и отказывает; стаб «читать рабочее дерево» сливает.
        verdict = verdict_text(sha, a, c, fields, status='FAIL', object_sha=object_sha,
                               pr_number='43' if case == 'wrong_pr_binding' else '42',
                               separator=separator)
    if case == 'worktree_only':
        write(harness, verdict_path, verdict)
        evidence = git(harness, 'rev-parse', 'HEAD')
    else:
        write(harness, verdict_path, verdict)
        evidence = commit(harness, 'critic evidence', 'critic')
    if case == 'worktree_repair':
        # Рабочее дерево «починено» после коммита: accept вместо FAIL.
        write(harness, verdict_path,
              verdict_text(sha, a, c, fields, status='accept', object_sha=object_sha,
                           pr_number='43' if case == 'wrong_pr_binding' else '42',
                           separator=separator))
    git(harness, 'update-ref', 'refs/remotes/origin/main', evidence)
    if case == 'unreachable_ref':
        git(harness, 'update-ref', 'refs/remotes/origin/main', git(harness, 'rev-parse', 'HEAD^'))

    state = {
        'pr': {'title': 'COMPLIOR-186 architectural correction', 'author': {'login': 'steward'},
               'headRefOid': sha, 'baseRefName': 'main'},
        'operator': 'station-orchestrator',
        'checks': [{'name': 'architecture', 'status': 'completed', 'conclusion': 'success',
                    'app': {'slug': 'github-actions'}}],
    }
    if case == 'no_complior':
        state['pr']['title'] = 'Architectural correction'
    if case == 'author_casefold':
        state['pr']['author']['login'] = 'Station-Orchestrator'
    if case == 'author_unicode_lookalike':
        state['pr']['author']['login'] = 'station\uff0dorchestrator'
    if case == 'author_space_login':
        state['pr']['author']['login'] = 'station-orchestrator '
    if case == 'author_empty':
        state['pr']['author']['login'] = ''
    if case == 'author_bot_suffix':
        state['pr']['author']['login'] = 'station-orchestrator[bot]'
    if case == 'ci_red':
        state['checks'][0]['conclusion'] = 'failure'
    if case == 'ci_architecture_missing':
        state['checks'][0]['name'] = 'unrelated-quality'
    if case == 'title_two_ids':
        state['pr']['title'] = 'COMPLIOR-186 and COMPLIOR-187 architectural correction'
    if case == 'title_lowercase_id':
        state['pr']['title'] = 'complior-186 architectural correction'
    if case == 'title_suffixed_id':
        state['pr']['title'] = 'COMPLIOR-186a architectural correction'
    if case == 'foreign_architecture_app':
        state['checks'][0]['app'] = {'slug': 'evil-ci', 'owner': {'login': 'attacker'}}
    if case == 'ci_skipped':
        state['checks'][0]['conclusion'] = 'skipped'
    if case == 'ci_neutral':
        state['checks'][0]['conclusion'] = 'neutral'
    if case == 'ci_cancelled':
        state['checks'][0]['conclusion'] = 'cancelled'
    if case == 'ci_in_progress':
        state['checks'][0]['status'] = 'in_progress'
        state['checks'][0]['conclusion'] = None
    if case == 'ci_two_architecture':
        state['checks'] = [
            {'name': 'architecture', 'status': 'completed', 'conclusion': 'success',
             'app': {'slug': 'evil-ci'}},
            {'name': 'architecture', 'status': 'completed', 'conclusion': 'failure',
             'app': {'slug': 'github-actions'}}]
    if case == 'paginated_red_run':
        filler = [{'name': 'unit-%d' % i, 'status': 'completed', 'conclusion': 'success',
                   'app': {'slug': 'github-actions'}} for i in range(99)]
        state['check_pages'] = [
            {'total_count': 101, 'check_runs': filler + [dict(state['checks'][0])],
             '_links': {'next': {'href': 'https://api.github.com/repos/a3ka/CompliorOS-architecture/'
                                         'commits/%s/check-runs?page=2' % sha}}},
            {'total_count': 101,
             'check_runs': [{'name': 'security', 'status': 'completed', 'conclusion': 'failure',
                             'app': {'slug': 'github-actions'}}]}]
    write(tmp, 'state.json', json.dumps(state))
    bin_dir = tmp / 'bin'
    bin_dir.mkdir()
    for name, program in (('gh', FAKE_GH), ('npm', FAKE_NPM)):
        path = write(bin_dir, name, program)
        path.chmod(0o755)
    env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ['PATH'],
               TOY_STATE=str(tmp / 'state.json'), TOY_MERGE_LOG=str(tmp / 'merged.json'), TOY_HEAD=sha,
               HARNESS_SESSION_HOME=str(tmp / 'sessions'))
    if case == 'no_git':
        # «нет .git» должно означать ровно отсутствие Git-метаданных, а не
        # случайный репозиторий ВЫШЕ по дереву (TMPDIR батареи может лежать
        # внутри рабочего дерева станции): потолок подъёма останавливает поиск.
        env['GIT_CEILING_DIRECTORIES'] = str(tmp)
    # ── Б-1 (ревьюер 186 вызов 1): слияние судит ТО дерево, которое принято. ────
    # Checkout обязан стоять ровно на head PR и быть чистым; миры ниже уводят
    # checkout (main, detached, чужая ветка на том же sha — законно), пачкают
    # дерево (untracked, modified, подмена baseline — нападение) или ломают
    # Git-инфраструктуру (нет .git / мелкий клон — нечем судить).
    if case in ('checkout_main_l1', 'checkout_main_l2', 'checkout_main_l3'):
        check = call(['git', 'switch', '-q', 'main'], root)
        if check.returncode:
            raise RuntimeError(check.stderr)
    if case == 'dirty_untracked_l1':
        write(root, 'notes-untracked.txt', 'мусор вне индекса\n')
    if case == 'dirty_modified_l1':
        path = root / 'architecture/description.md'
        path.write_text(path.read_text(encoding='utf-8') + 'локальная правка вне коммита\n',
                        encoding='utf-8')
    if case == 'dirty_baseline_swap_l3':
        # подмена baseline в рабочем дереве: npm check на ГРЯЗНОМ дереве сказал бы
        # PASS (L1), а слитый коммит несёт L3 — дверь обязана отказаться ДО check
        write(root, 'governance/baseline/approved.json',
              json.dumps({'moduleBoundaries': {'api': ['identity']},
                          'resources': {'identity': 'public'}}))
    if case == 'dirty_reverted_l1':
        path = root / 'architecture/description.md'
        path.write_text(path.read_text(encoding='utf-8') + 'временная правка\n', encoding='utf-8')
        check = call(['git', 'checkout', '--', 'architecture/description.md'], root)
        if check.returncode:
            raise RuntimeError(check.stderr)
    if case == 'detached_head_l1':
        check = call(['git', 'switch', '-q', '--detach', sha], root)
        if check.returncode:
            raise RuntimeError(check.stderr)
    if case == 'other_branch_at_head':
        check = call(['git', 'switch', '-q', '-c', 'review-copy'], root)
        if check.returncode:
            raise RuntimeError(check.stderr)
    if case == 'no_git':
        shutil.rmtree(root / '.git')
    if case == 'shallow_clone':
        clone = tmp / 'shallow'
        clone_result = subprocess.run(
            ['git', 'clone', '-q', '--depth', '1', '--branch', 'pr-42',
             'file://' + str(root), str(clone)], capture_output=True, text=True)
        if clone_result.returncode:
            raise RuntimeError(clone_result.stderr)
        root = clone
    extra = ['--evidence-ref', evidence, '--verdict', verdict_path,
             '--author-session', a, '--critic-session', c, '--merger-session', m]
    return root, env, extra


CASES = {
    'l1_merge': (0, None),
    # 252: GitHub-review заменён закоммиченным вердиктом; транспорт и состояние
    # вердикта перенесены, различение клеток сохранено.
    'no_accept': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'accept_other_head': (1, 'VERDICT_OBJECT_MISMATCH'),
    'accept_author': (1, 'ACTORS_NOT_INDEPENDENT'),
    'accept_fact_foreign': (1, 'CRITIC_MODEL_MISMATCH'),
    'ci_red': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'ci_architecture_missing': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'l2_without_owner': (1, 'L2_OWNER_APPROVAL_REQUIRED'),
    'l3_without_owner': (1, 'L3_OWNER_APPROVAL_REQUIRED'),
    'no_complior': (1, 'NO_COMPLIOR_ID'),
    'author_merger': (1, 'ACTORS_NOT_INDEPENDENT'),
    'title_two_ids': (1, None),
    # логины GitHub больше не решают допуск: разные байты логина — тот же
    # аккаунт, но дверь их НЕ различает; различение перенесено на session-id.
    'author_casefold': (0, None),
    'model_second_field': (1, 'CRITIC_VERDICT_INVALID'),
    'accept_not_first': (1, None),
    'foreign_architecture_app': (1, None),
    'paginated_red_run': (1, None),
    'title_lowercase_id': (1, 'NO_COMPLIOR_ID'),
    'title_suffixed_id': (1, 'NO_COMPLIOR_ID'),
    'author_unicode_lookalike': (0, None),
    'author_space_login': (0, None),
    'author_empty': (2, None),
    'author_bot_suffix': (0, None),
    'accept_case': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'accept_trailing_space': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'sud_no_sha': (1, 'CRITIC_VERDICT_INVALID'),
    'sud_foreign_sha': (1, 'CRITIC_VERDICT_INVALID'),
    'review_not_approved': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'model_empty_value': (1, 'CRITIC_MODEL_MISMATCH'),
    'model_case_distorted': (1, 'CRITIC_MODEL_MISMATCH'),
    'ci_skipped': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'ci_neutral': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'ci_cancelled': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'ci_in_progress': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'ci_two_architecture': (1, 'CI_NOT_GREEN_ON_HEAD'),
    # 186 v+1: назначение модели критика — из toy-реестра харнесса двери
    'registry_terra': (0, None),
    'registry_sol': (0, None),
    'registry_fallback_change': (0, None),
    'accept_fact_glm': (1, 'CRITIC_MODEL_MISMATCH'),
    # клетки ослабления сравнения модель-факт (блокирующая находка
    # вердикта Crit186V2): fallback тира / то же семейство / подстрока
    'accept_fact_fallback': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_same_family': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_superstring': (1, 'CRITIC_MODEL_MISMATCH'),
    # клетки нормализации значения модель-факт (блокирующая находка
    # вердикта Crit186V2b): форма записи не расширяет множество
    # принимаемых значений — пробелы/NFKC/bare/суффикс
    'accept_fact_padded': (1, 'CRITIC_MODEL_MISMATCH'),
    # Арбитраж 186-1 РЕШЕНИЕ 2: четыре ОДНОСТОРОННИХ экземпляра SPACE/TAB
    # (ведущий/хвостовой); двусторонний смешанный сохранён выше — каждый
    # экземпляр исполняется отдельным миром и различим своим выводом
    'accept_fact_padded_lead_space': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_padded_lead_tab': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_padded_tail_space': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_padded_tail_tab': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_fullwidth': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_bare': (1, 'CRITIC_MODEL_MISMATCH'),
    'accept_fact_suffixed': (1, 'CRITIC_MODEL_MISMATCH'),
    'registry_missing': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'registry_invalid_json': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'registry_no_critic_role': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'registry_no_tier': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'registry_alias_unresolvable': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'registry_model_empty': (1, 'CRITIC_MODEL_UNRESOLVED'),
    # Н-1 (вердикт Adv186Impl): подстрока `модель-факт=` внутри чужого имени
    # поля — слияния нет; законная левая граница `;`+пробелы — контроль зелёный
    'field_renamed_foreign': (1, 'CRITIC_VERDICT_INVALID'),
    'field_inside_other_name': (1, 'CRITIC_VERDICT_INVALID'),
    'field_after_separator_spaces': (0, None),
    # Н-2 (Adv186Impl): реестр канонически от файла скрипта, не от каталога
    # ссылки; контроль — та же раскладка без симлинка, из своего дерева
    'symlink_foreign_registry': (1, 'CRITIC_MODEL_MISMATCH'),
    'own_tree_foreign_neighbor': (1, 'CRITIC_MODEL_MISMATCH'),
    # Н-3 (Adv186Impl): алиас-цикл — неразрешимое назначение, отказ
    # CRITIC_MODEL_UNRESOLVED при честном факте и при факте-алиасе; контроль —
    # чужая алиасная семья не ломает честное разрешение
    'alias_cycle_honest_fact': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'alias_cycle_fact_alias': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'alias_other_family_control': (0, None),
    # Б-1: checkout не на head PR / грязное дерево — именованный отказ ДО npm check
    'checkout_main_l1': (1, 'CHECKOUT_NOT_AT_PR_HEAD', 'main'),
    'checkout_main_l2': (1, 'CHECKOUT_NOT_AT_PR_HEAD', 'main'),
    'checkout_main_l3': (1, 'CHECKOUT_NOT_AT_PR_HEAD', 'main'),
    'dirty_untracked_l1': (1, 'CHECKOUT_DIRTY'),
    'dirty_modified_l1': (1, 'CHECKOUT_DIRTY'),
    'dirty_baseline_swap_l3': (1, 'CHECKOUT_DIRTY'),
    # законные состояния: откат, detached на head, иная ветка на том же sha
    'dirty_reverted_l1': (0, None),
    'detached_head_l1': (0, None),
    'other_branch_at_head': (0, None),
    # нечем судить: Git-инфраструктура недоступна / мелкий клон без main
    'no_git': (2, None, ''),
    'shallow_clone': (2, None),
    # 252: транспорт закоммиченного вердикта и независимость акторов —
    # клетки новой грамматики (перенос шагов 2–3 двери)
    'worktree_only': (1, 'NO_COMMITTED_CRITIC_VERDICT'),
    'worktree_repair': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'unreachable_ref': (1, 'EVIDENCE_REF_NOT_AUTHORIZED'),
    'trace_author_denied': (1, 'ACTOR_TRACE_MISMATCH'),
    'plan_foreign': (1, 'CRITIC_MODEL_MISMATCH'),
    'steward_author': (0, None),
}
MUTATIONS = {
    # ── шаги 2–3 двери в грамматике 252 ─────────────────────────────────────
    'skip_accept': ("if lines[0] != 'accept':", 'if False:', 'no_accept'),
    'skip_head': ('if evidence_object != sha:', 'if False:', 'accept_other_head'),
    'skip_author': ("if len({author_session, critic_session, merger_session}) != 3:",
                    'if False:', 'accept_author'),
    'skip_merger': ("if len({author_session, critic_session, merger_session}) != 3:",
                    'if False:', 'author_merger'),
    'skip_family': ("if fields['модель-факт'] != critic_model:",
                    "if fields['модель-факт'] not in (critic_model, 'openai-codex/gpt-6-sol'):",
                    'accept_fact_foreign'),
    'skip_model_plan': ("if fields['модель-план'] != critic_model:", 'if False:', 'plan_foreign'),
    'skip_evidence_ref': ('if not admitted:', 'if False:', 'unreachable_ref'),
    'skip_evidence_commit': ("raw = git_evidence('show', evidence_ref + ':' + verdict)",
                              "raw = (harness / verdict).read_text(encoding='utf-8')", 'worktree_repair'),
    'skip_trace_allowed': ("if row != (role, model, 'allowed', session, expected_object):",
                           'if False:', 'trace_author_denied'),
    # Замкнутый набор полей СУД и сверка SHA — одна проверка (контракт 252),
    # поэтому её отключение наблюдаемо на пяти входах сразу.
    'skip_sud_fields': ("if len(pairs) != len(names) or {p[0] for p in pairs} != set(names)"
                        " or any(p[1] != '=' for p in pairs) or fields['SHA'] != sha:",
                        'if False:', 'model_second_field'),
    'skip_sud_sha': ("if len(pairs) != len(names) or {p[0] for p in pairs} != set(names)"
                     " or any(p[1] != '=' for p in pairs) or fields['SHA'] != sha:",
                     'if False:', 'sud_no_sha'),
    'skip_sud_sha_value': ("if len(pairs) != len(names) or {p[0] for p in pairs} != set(names)"
                           " or any(p[1] != '=' for p in pairs) or fields['SHA'] != sha:",
                           'if False:', 'sud_foreign_sha'),
    'wrong_field': ("if len(pairs) != len(names) or {p[0] for p in pairs} != set(names)"
                    " or any(p[1] != '=' for p in pairs) or fields['SHA'] != sha:",
                    'if False:', 'field_renamed_foreign'),
    'wrong_field_foreign_name': ("if len(pairs) != len(names) or {p[0] for p in pairs} != set(names)"
                                 " or any(p[1] != '=' for p in pairs) or fields['SHA'] != sha:",
                                 'if False:', 'field_inside_other_name'),
    'stub_separator_tight': ("pairs = [part.lstrip(' \\t').partition('=') for part in lines[5][5:].split(';')]",
                             "pairs = [part.partition('=') for part in lines[5][5:].split(';')]",
                             'field_after_separator_spaces'),
    'stub_hardcode_glm': ('= assigned_critic_model()', "= 'zai/glm-5.3'", 'registry_terra'),
    'stub_hardcode_gpt': ('= assigned_critic_model()', "= 'openai-codex/gpt-6.1-terra'", 'l1_merge'),
    'stub_first_tier': ("name = roles.get('critic') if isinstance(roles, dict) else None",
                        "name = next(iter(registry.get('tiers', {}))) if isinstance(registry.get('tiers'), dict) else None",
                        'registry_terra'),
    # Молчаливый fallback вместо именованного отказа: назначение неразрешимо →
    # дверь продолжает с чужой моделью. Подстановка — ГЛМ, но НЕ та строка,
    # которой в мире помечен факт суда: иначе мутант дошёл бы до гейта трассы
    # и умер бы инфраструктурным rc 2, а различался бы только кодом возврата,
    # а не предметным исходом (К-08).
    'stub_silent_glm_fallback': (
        "    critic_model = assigned_critic_model()\n"
        "    if critic_model is None:\n"
        "        return fail('CRITIC_MODEL_UNRESOLVED')",
        "    critic_model = assigned_critic_model()\n"
        "    if critic_model is None:\n"
        "        critic_model = 'zai/glm-4.6'", 'registry_missing'),
    # стабы ослабления сравнения — каждый к входу, где его дефект наблюдаем
    # (Н-39): образец — мутации UM-1/UM-2/UM-3 вердикта Crit186V2
    'stub_fallback_tolerated': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'] not in (critic_model, "
        "(lambda r: r['models'].get(r['tiers'][r['roles']['critic']].get('fallback', '')[1:]))"
        "(json.loads(REGISTRY.read_text(encoding='utf-8')))):",
        'accept_fact_fallback'),
    'stub_family_prefix': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'].split('/', 1)[0] != critic_model.split('/', 1)[0]:",
        'accept_fact_same_family'),
    'stub_substring': (
        "if fields['модель-факт'] != critic_model:",
        "if critic_model not in fields['модель-факт']:",
        'accept_fact_superstring'),
    # стабы нормализации сравнения — образец мутаций NM_strip_fact/
    # NM_strip_both/NM_nfkc/NM_bare_equiv/NM_endswith вердикта Crit186V2b;
    # каждый к входу, где его дефект наблюдаем (Н-39)
    'stub_strip_fact': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'].strip() != critic_model:",
        'accept_fact_padded'),
    # одностороннее обрезание значения — Арбитраж 186-1 РЕШЕНИЕ 2
    # (образец NM_lstrip/NM_rstrip критика Crit186V3): lstrip/rstrip
    # различимы только на чистых односторонних входах (Н-39)
    'stub_lstrip_fact': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'].lstrip() != critic_model:",
        'accept_fact_padded_lead_space'),
    'stub_rstrip_fact': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'].rstrip() != critic_model:",
        'accept_fact_padded_tail_space'),
    'stub_nfkc': (
        "if fields['модель-факт'] != critic_model:",
        "if __import__('unicodedata').normalize('NFKC', fields['модель-факт']) != "
        "__import__('unicodedata').normalize('NFKC', critic_model):",
        'accept_fact_fullwidth'),
    'stub_bare_equiv': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'] not in (critic_model, critic_model.split('/', 1)[-1]):",
        'accept_fact_bare'),
    'stub_endswith': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'] != critic_model and not fields['модель-факт'].endswith(critic_model):",
        'accept_fact_suffixed'),
    'skip_model_empty': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'] not in (critic_model, ''):",
        'model_empty_value'),
    'skip_model_case': (
        "if fields['модель-факт'] != critic_model:",
        "if fields['модель-факт'].casefold() != critic_model:",
        'model_case_distorted'),
    # ── шаги 1, 4–7 двери: без ослабления (контракт 252, инвариант И4) ────────
    'skip_ci': ("c['conclusion'] != 'success'", 'False', 'ci_red'),
    'skip_architecture_ci': ("not any(c.get('name') == 'architecture' for c in runs)",
                             'False', 'ci_architecture_missing'),
    'skip_baseline': ('if mismatches:', 'if False:', 'l2_without_owner'),
    'skip_l3': ("return fail('L3_OWNER_APPROVAL_REQUIRED')",
                "return fail('L2_OWNER_APPROVAL_REQUIRED')", 'l3_without_owner'),
    'skip_id': ('if len(work_items) != 1:', 'if False:', 'no_complior'),
    'skip_head_pin': ("'--match-head-commit', sha", "'--delete-branch'", 'l1_merge'),
    'skip_unique_id': ('if len(work_items) != 1:', 'if not work_items:', 'title_two_ids'),
    'skip_id_case': ("re.findall(r'\\bCOMPLIOR-[0-9]+\\b', pr['title'])",
                     "re.findall(r'\\bCOMPLIOR-[0-9]+\\b', pr['title'], re.IGNORECASE)",
                     'title_lowercase_id'),
    'skip_id_edge': ("re.findall(r'\\bCOMPLIOR-[0-9]+\\b', pr['title'])",
                     "re.findall(r'\\bCOMPLIOR-[0-9]+', pr['title'])", 'title_suffixed_id'),
    'skip_login_empty': ("raise RuntimeError('в PR нет автора — слияние невозможно судить')",
                         'pass', 'author_empty'),
    'skip_ci_skipped': ("c['conclusion'] != 'success'", "c['conclusion'] == 'failure'",
                        'ci_skipped'),
    'skip_ci_neutral': ("c['conclusion'] != 'success'",
                        "c['conclusion'] not in ('success', 'neutral')", 'ci_neutral'),
    'skip_ci_cancelled': ("c['conclusion'] != 'success'",
                          "c['conclusion'] not in ('success', 'cancelled')", 'ci_cancelled'),
    'skip_ci_status': ("c['status'] != 'completed' or c['conclusion'] != 'success'",
                       "c['conclusion'] == 'failure'", 'ci_in_progress'),
    'skip_ci_siblings': ("if any(c['status'] != 'completed' or c['conclusion'] != 'success' for c in runs):\n"
                         "        return fail('CI_NOT_GREEN_ON_HEAD')\n"
                         "    if not runs or not any(c.get('name') == 'architecture' for c in runs):\n"
                         "        return fail('CI_NOT_GREEN_ON_HEAD')\n"
                         "    if any(c.get('app', {}).get('slug') != 'github-actions'\n"
                         "           for c in runs if c['name'] == 'architecture'):\n"
                         "        return fail('CI_FOREIGN_ARCHITECTURE_APP')",
                         "if not any(c.get('name') == 'architecture' and c['conclusion'] == 'success'"
                         " for c in runs):\n"
                         "        return fail('CI_NOT_GREEN_ON_HEAD')",
                         'ci_two_architecture'),
    # Б-1: сверка checkout с head PR и чистотой дерева снята — раньше зелёная
    # приёмка; каждый стаб различим на СВОЕЙ клетке (Н-39)
    'skip_head_checkout': ('if head != sha:', 'if False:', 'checkout_main_l1'),
    'skip_dirty': ("if call(['git', 'status', '--porcelain'], project).strip():",
                   'if False:', 'dirty_untracked_l1'),
    # стабы вердикта Adv186Impl (Н-1/Н-2/Н-3) — каждый к входу, где его дефект
    # НАБЛЮДАЕМ (Н-39); повторные привязки той же мутации — вторым входам того
    # же дефекта; контроли ловят пере-жатые мутации (сепаратор без пробелов,
    # реестр по cwd, алиасность чужой семьи)
    'symlink_cwd_registry': (
        "REGISTRY = Path(__file__).resolve().parent / 'config' / 'agent_models.json'",
        "REGISTRY = Path(os.path.abspath(__file__)).parent / 'config' / 'agent_models.json'",
        'symlink_foreign_registry'),
    'cwd_registry': (
        "REGISTRY = Path(__file__).resolve().parent / 'config' / 'agent_models.json'",
        "REGISTRY = Path.cwd() / 'config' / 'agent_models.json'",
        'own_tree_foreign_neighbor'),
    'alias_terminal': (
        "    if isinstance(model, str) and model.strip() and not model.startswith('@'):\n"
        "        return model\n"
        "    return None",
        "    if isinstance(model, str) and model.strip():\n"
        "        return model\n"
        "    return None",
        'alias_cycle_fact_alias'),
    'alias_terminal_honest_fact': (
        "    if isinstance(model, str) and model.strip() and not model.startswith('@'):\n"
        "        return model\n"
        "    return None",
        "    if isinstance(model, str) and model.strip():\n"
        "        return model\n"
        "    return None",
        'alias_cycle_honest_fact'),
    'stub_alias_any_family': (
        "    if isinstance(model, str) and model.strip() and not model.startswith('@'):\n"
        "        return model\n"
        "    return None",
        "    if (isinstance(model, str) and model.strip() and not model.startswith('@')\n"
        "            and not any(isinstance(value, str) and value.startswith('@')\n"
        "                        for value in models.values())):\n"
        "        return model\n"
        "    return None",
        'alias_other_family_control'),
}


def control_source():
    """Контроль двери 186 в грамматике 252.

    Основа контроля — fixtures/workshop_project/architecture_steward_186/door_control.py
    (его собственные шаги 1, 4–7 не тронуты); блок шагов 2–3 заменён на
    грамматику 252: три актора по трассе и закоммиченный critic accept.
    Якоря.splice проверяются на единственность — молчаливый промах недопустим.
    """
    text = (HERE / 'door_control.py').read_text(encoding='utf-8')
    head = text.index('import json\n')
    text = CONTROL_HEADER_252 + text[head:]
    args_start = text.index(CONTROL_ARGS_START)
    text = text[:args_start] + CONTROL_ARGS_BLOCK + text[args_start + len(CONTROL_ARGS_START):]
    id_start = text.index(CONTROL_ID_START)
    text = text[:id_start] + CONTROL_ID_BLOCK + text[id_start + len(CONTROL_ID_START):]
    start = text.index(CONTROL_BLOCK_START)
    end = text.index(CONTROL_BLOCK_END) + len(CONTROL_BLOCK_END)
    return text[:start] + CONTROL_ACTORS_252 + text[end:]


def subject_outcome(result, merged):
    """Предметный исход прогона: слияние (с его argv) либо именованный отказ.

    Инфраструктурный сбой (rc 2) и необработанное исключение предметным
    исходом НЕ являются: у них нет ни слияния, ни именованного отказа. Стаб,
    пойманный только потому, что он упал с rc 1, — не пойман (К-08).
    """
    if merged is not None:
        return ('MERGE', tuple(merged))
    for line in result.stdout.splitlines():
        token = line.strip()
        if re.fullmatch(r'[A-Z][A-Z0-9_]*', token):
            return ('REFUSE', token)
    return None


def run_once(source, case, text, door=False):
    """Один прогон двери или контроля в свежем мире: (ok, result, merged)."""
    with tempfile.TemporaryDirectory(prefix='arch-door-186-') as directory:
        tmp = Path(directory)
        project, env, extra = world(tmp, case, source)
        if door:
            control = write(tmp / 'harness' / 'scripts', 'merge_architecture_pr.sh', text)
        else:
            control = write(tmp / 'harness', 'control.py', text)
        if case == 'symlink_foreign_registry':
            # Н-2 (Adv186Impl): дверь зовётся по СИМЛИНКУ из чужого дерева —
            # стаб читает реестр, соседний со ССЫЛКОЙ; честная дверь
            # канонизирует путь скрипта и читает реестр своего дерева.
            link_name = ('control.py' if control.suffix == '.py'
                         else 'scripts/merge_architecture_pr.sh')
            link = tmp / 'other' / link_name
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(control)
            control = link
        ok, result = check(project, env, control, case, extra)
        log = Path(env['TOY_MERGE_LOG'])
        merged = json.loads(log.read_text()) if log.exists() else None
        return ok, result, merged


def check(root, env, script, case, extra):
    prefix = ['python3', str(script)] if script.suffix == '.py' else ['bash', str(script)]
    result = call(prefix + [str(root), '42'] + list(extra), root, env)
    expected = CASES[case]
    expected_rc, expected_reason = expected[0], expected[1]
    branch = expected[2] if len(expected) > 2 else 'pr-42'
    log = Path(env['TOY_MERGE_LOG'])
    merged = json.loads(log.read_text()) if log.exists() else None
    if expected_rc == 0:
        expected = ['pr', 'merge', '42', '-R', REPO, '--merge', '--match-head-commit', env['TOY_HEAD']]
        parents = call(['git', 'rev-list', '--parents', '-n', '1', 'HEAD'], root).stdout.split()
        return (result.returncode == 0 and merged == expected and len(parents) == 3
                and parents[2] == env['TOY_HEAD']), result
    if expected_rc == 2:
        return (result.returncode == 2 and merged is None
                and call(['git', 'branch', '--show-current'], root, env).stdout.strip() == branch), result
    return (result.returncode == expected_rc
            and (expected_reason is None or expected_reason in result.stdout.splitlines())
            and merged is None
            and call(['git', 'branch', '--show-current'], root, env).stdout.strip() == branch), result


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--model', action='store_true')
    group.add_argument('--stabs', action='store_true')
    group.add_argument('--repo', type=Path)
    args = parser.parse_args()
    source = (args.repo or DEFAULT_REPO).resolve()
    if not (source / '.git').exists():
        parser.error('ожидается корень Git-репозитория')
    failed = False
    jobs = [(name, case, old, new) for name, (old, new, case) in MUTATIONS.items()] if args.stabs else [
        (case, case, None, None) for case in CASES]
    honest = {}
    for name, case, old, new in jobs:
        if args.stabs:
            # v+1: контроль исполняется из изолированной install-копии
            # tmp/harness/control.py, чтобы назначение critic читалось из
            # toy-реестра tmp/harness/config/agent_models.json, а не из
            # живого дерева харнесса.
            original = control_source()
            if original.count(old) != 1:
                raise RuntimeError('non-unique mutant anchor: ' + name)
            original = original.replace(old, new)
            if name == 'skip_baseline':
                fallback = "if status['baselineStatus'] != 'PASS' or status['contractReadiness']['incompatibleContracts']:"
                if original.count(fallback) != 1:
                    raise RuntimeError('missing baseline fallback mutant anchor')
                original = original.replace(fallback, 'if False:')
            # Стаб обязан БЫТЬ исполняемым: синтаксическая поломка — не
            # предметное различение, а сломанный стаб (К-08). Компиляция
            # мутанта — ДО исполнения; упавший стаб честно помечается BROKEN
            # и пойманным НЕ считается.
            try:
                compile(original, 'control.py', 'exec')
            except SyntaxError as error:
                print(f'186 door {name} BROKEN: мутант не компилируется: {error}')
                failed = True
                continue
            ok, result, merged = run_once(source, case, original)
            mutant = subject_outcome(result, merged)
            if case not in honest:
                _, honest_result, honest_merged = run_once(source, case, control_source())
                honest[case] = subject_outcome(honest_result, honest_merged)
            # Пойман — ПРЕДМЕТНОЕ различение: исход мутанта отличается от
            # исхода честного контроля на той же клетке, и исход мутанта —
            # слияние либо именованный отказ (не traceback и не rc 2).
            caught = (not ok and result.returncode != 2 and mutant is not None
                      and mutant != honest[case])
            print(f'186 door {name} {"caught" if caught else "ZHIV"}: rc={result.returncode} '
                  f'output={result.stdout.strip()} {result.stderr.strip()}')
            failed |= not caught
            continue
        if args.model:
            text = control_source()
            door = False
        else:
            door_script = source / 'scripts/merge_architecture_pr.sh'
            if not door_script.is_file():
                print(f'186 door {name} KRASNO: merge door missing')
                failed = True
                continue
            # Субъект тоже из изолированной install-копии tmp/harness/scripts/,
            # реестр — тот же toy tmp/harness/config/agent_models.json.
            text = door_script.read_text(encoding='utf-8')
            door = True
        ok, result, merged = run_once(source, case, text, door=door)
        label = 'ok' if ok else 'KRASNO'
        print(f'186 door {name} {label}: rc={result.returncode} output={result.stdout.strip()} {result.stderr.strip()}')
        failed |= not ok
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
