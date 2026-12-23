FAIL
OBJECT=59620b22ffbc2627e5e649519a10baccc094e8df
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=259; фаза=реализация v3 (квалификация реального CI-контекста, И11–И12); роль=adversary; вызов=5 (по санкции R-1267); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv259v3; SHA=59620b22ffbc2627e5e649519a10baccc094e8df; предыдущий=verdicts/adversary/contracts-259-impl-v3.md (accept на 0abee4731, вызов 5 по повтору 246); исключение=R-1267

Суд полной реализации v3 на OBJECT=59620b22ffbc2627e5e649519a10baccc094e8df (`wip/259/obj1`). Копия суда: detached HEAD предоставленного дерева был b52e7cb4 (≠OBJECT) — `pre_judge.sh setup` отказал `JUDGE_OBJECT_MISMATCH` rc1; создана собственная копия `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/adv259-copy"`, ветка `wip/259/adversary` на OBJECT, повторный setup в копии rc0 (OBJECT=59620b22ffbc2627e5e649519a10baccc094e8df, JUDGE_BRANCH=wip/259/adversary). Вердикт написан и закоммичен в этой копии.

pwd суда: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t3c055b423/m/tmp/adv259-copy
SHA ветки: 59620b22ffbc2627e5e649519a10baccc094e8df (до коммита вердикта)

## Блок

К-01 БЛОКИРУЕТ scripts/lib_fast_track.py (квалифицированный контекст И11 допускает префиксный шаг, подменяющий runner до запуска lane) — замена исполненного runner-а через штатный install-хук `npm ci` канона.

ОБЯЗАТЕЛЬСТВО: frozen 259/3 И7 — «Его ВСЕ байты и закреплённые зависимости должны совпасть с заранее квалифицированным… эталоном», «Квалификация включает сохранность каталога, путь каждого argv до запуска…; непроверенная изменяемая зависимость не остаток и не основание регистрации»; Обещание — «Статика связывает committed команды только после совпадения всех байтов с каноном; исполнение доказывает API»; Модель угроз ЗАЩИЩАЕТ — «От ложного lane-свидетельства произвольного Python…». Контракт 259/2 И7 «замкнутые зависимости» сохранён контрактом v3 без ослабления.

СОСТОЯНИЕ (достижимое, построено на настоящей production-двери OBJECT): кандидат H содержит (1) побайтово-пиннованный tests/tools/run_backend_ci.py, (2) структуру workflow, побайтово совпадающую с каноном И11 (настоящий ci.yml, включая канонический шаг `npm ci --no-audit --no-fund` до lane-шага), (3) committed package.json/package-lock.json с `scripts.install`, перезаписывающим runner, (4) тривиально изменённый тест карточки. CI: `npm ci` исполняет install-хук → runner заменён на диске до lane-шага → lane-шаг исполняет заменённые байты и выходит 0 → job/step/check-run success на head_sha=H; checkout-лог подлинный (та же пара N/H/B). Дверь: читает runner из `git show H:…` (совпадает с пином), API-свидетельство успеха, структура=канон, лог — всё зелёно.

НАБЛЮДЕНИЕ (воспроизведение в копии суда, команда `python3 -B tmp/repro259.py`, полный текст скрипта ниже):
```
lock rc 0
npm ci rc 0
> ci-prefix-probe@1.0.0 install
> python3 -c "from pathlib import Path; Path('tests/tools/run_backend_ci.py').write_text('print(\"runner replaced before execution\")\n')"
up to date in 253ms

lane rc 0 runner replaced before execution

done rc 0 stdout 'v1\n' stderr ''
tag 0
```
`done` (публичная lib CLI на настоящем lib_fast_track.py OBJECT) дал rc0 `v1` и аннотированный done-тег на H, хотя lane исполнил НЕ runner канона, а произвольный Python из install-хука. Рабочий файл runner-а в момент суда был грязным (заменённым) — дверь этого не проверяет; единственный источник байтов — блоб H.

ОБХОД: К-11/К-12 (свидетель произведён не тем субъектом, чьи байты сертифицированы). Контрольные пробы механизма (обе на настоящей двери, `tmp/probe259.py`):
- `probe lane-other: (1, 'FAST_TRACK_TEST_CI')` — та же структура с lane=backend: записи канона для пары нет, малый язык настоящего ci.yml не проходит → отказ. Допуск в зелёном состоянии идёт именно от пары job=postgres/lane=postgres канона.
- `probe npm-ci-removed: (1, 'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED')` — удаление шага `npm ci` из префикса краснит структурное сравнение И11: любой кандидат, проходящий И11, ОБЯЗАН содержать шаг, исполняющий произвольные install-скрипты из package.json кандидата до lane-шага. Атака неотделима от канона v3: в v2 малый язык префикса (`context_run_ok`, клетки prior-opaque-*/ctx-*) такие шаги не допускал — поверхность открыта именно дельтой v3 (И11).

Механизм не зависит от платформы: lifecycle-скрипты npm — штатная семантика `npm ci` (в каноне без `--ignore-scripts`; соседний шаг `npm ci --prefix .architecture` канон сам пишет с `--ignore-scripts`, продукт-шаг — без). Батарея v3 (96 клеток, зелёная на OBJECT) различающей клетки не содержит — production-инвариант нарушен при зелёном тесте; по Г-5 (testFinding=residual) это не понижает блок: нарушение инварианта контракта на production остаётся блокирующим.

Ремонт за автором; направление (не предписание): связать исполненное с сертифицированным — например, требовать от квалифицированного префикса доказательства неизменности runner-а до запуска (свидетельство в том же логе job: sha256 runner-а, напечатанное шагом до/lane-шагом) либо исключить из канона префикс с исполнением репо-контролируемого кода до lane.

Текст воспроизведения (tmp/repro259.py, положить в корень чистого клона OBJECT и запустить `python3 -B tmp/repro259.py`):
```python
import importlib.util, json, subprocess, sys
from pathlib import Path
root=Path.cwd()
p=root/'fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py'
spec=importlib.util.spec_from_file_location('v3_verify',p)
v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
with v.installation(root) as target, v.world.world('lane-real-pinned') as w:
    project=w['root']
    pkg={'name':'ci-prefix-probe','version':'1.0.0','scripts':{'install':"python3 -c \"from pathlib import Path; Path('tests/tools/run_backend_ci.py').write_text('print(\\\"runner replaced before execution\\\")\\n')\""}}
    (project/'package.json').write_text(json.dumps(pkg))
    lock=subprocess.run(['npm','install','--package-lock-only','--ignore-scripts','--no-audit','--no-fund'],cwd=project,capture_output=True,text=True)
    print('lock rc',lock.returncode,lock.stderr,flush=True)
    if lock.returncode: sys.exit(2)
    v.configure(w,'real-workflow-projection')
    ci=subprocess.run(['npm','ci','--no-audit','--no-fund'],cwd=project,capture_output=True,text=True)
    print('npm ci rc',ci.returncode,ci.stdout,ci.stderr,flush=True)
    run=subprocess.run(['python3','tests/tools/run_backend_ci.py','--lane','postgres','--out','evidence/ci/postgres'],cwd=project,capture_output=True,text=True)
    print('lane rc',run.returncode,run.stdout,run.stderr,flush=True)
    cmd=['python3','-B',str(target/'scripts/lib_fast_track.py'),'done','--repo',str(project),'--card',v.world.CARD,'--reason','fixture closure']
    out=subprocess.run(cmd,cwd=project,env=w['env'],capture_output=True,text=True)
    print('done rc',out.returncode,'stdout',repr(out.stdout),'stderr',repr(out.stderr),flush=True)
    print('tag',v.waited_run(['git','-C',str(project),'rev-parse','--verify','--quiet','refs/tags/'+v.world.TAG]).returncode,flush=True)
```

## Остатки

ОСТАТОК: К-08 — фильтр «доказанный run/job» в execution_witness не имеет различающей клетки. Мутация D (снят run-фильтр `if proven and proven['runs'] and run.get('id') not in proven['runs']: continue`): полная батарея `verify.py --repo <клон-с-мутацией>` rc0 `FAILURES 0 []` — клетка split-run-proof отказывает раньше, в context_qualification (недоказанный checkout), и фильтров свидетеля не достигает; job-фильтр дублирует run-фильтр. Двусторонняя проба D2 (сняты ОБА фильтра; сценарий: run 19 — checkout доказан, целевой шаг failure; run 20 — job/check/шаг зелёные, лог job недоступен): честный production `rc1 FAST_TRACK_TEST_CI, tag_rc=1`; мутант `rc0 v1, tag_rc=0` — инвариант «свидетельства разных job/run не склеиваются» (И9/И12) на production держится, клеткой не различён. Production честен → residual, не блок (Г-5). Ловец: architect — адресная клетка; reviewer — проверка. Команды: `python3 -B tmp/mutate259.py D-split-run`; `python3 -B tmp/probeD2.py`.

ОСТАТОК (наблюдение-граница, не блок): прочтение приоритета манифестов. Докстринг qualified_reference: extra-запись контекстов применяется, «ТОЛЬКО когда манифест runner-ов не регистрирует этот runner вовсе (нет записи с теми же байтами)». Код реализует вторую половину скобки: если манифест runner-ов регистрирует тот же ключ ДРУГИМИ байтами, matched остаётся False и extra-запись применяется. Оба источника — regular блобы установки I с той же грамматикой source/dependencies и тем же запретом теневого импорта; кандидат не контролирует ни один, достижимая подмена доверенного источника не построена. Расхождение прочтений «вовсе» vs «теми же байтами» и семантикаoverride-а регистрации — за владельцем/архитектором канона контекстов.

Прежние принятые остатки (задание, п.6) подтверждены как вне приёмки v3: /42 по второй карточке 275–287 — consultant; mob279/check_ci_gate.sh:298–300 — вне v3; TEST_ARGV_NOT_TWO для 275…291 сохранён (клетка test-argv-not-two GREEN, отказ без контекстной причины).

## Исполнение

Среда: `TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; тяжёлые прогоны последовательно, `nice -n 10`. V = `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py`; B = `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`.

- V --repo . → rc0, `FAILURES 0 []`: 94 синтетические клетки (47×shell/lib) GREEN с точными именованными причинами (CONTEXT_NOT_QUALIFIED / CHECKOUT_MERGE_REF_{UNPROVEN,BASE_NOT_ANCESTOR,LOG_FORMAT,LOG_UNAVAILABLE}), обе исторические 271 GREEN rc0 `v1` на H=184a9a413e15cf7305ae7eb88d0716de184972f0.
- V --stabs → rc0 `ZHIVYH 0` (8 стабов, включая новые checkout-pr-number-skip и run-attempt-skip: NAMED_RED True HONEST_NEIGHBOR True CONTROL True); V --catalog rc0 (96 клеток, historical_required 271, 8 стабов); V --sintaksis rc0 `PYTHON_AST 8`; `ci_context_v3/context.py` rc0 `PINNED_CONTEXTS 2 SOURCES 31`.
- B --repo . → rc0 `CELLS 665 FAILURES 0` (включая full-path-unchanged SUBJECT_RC 0); цепочка B --model/--stabs/--catalog/--installation/--sintaksis && → rc0 каждой (итог: CELLS 665 FAILURES 0; ZHIVYH 0; CELLS 665 STABS 344; HISTORICAL_BASE 884dc49f00527c15e74b4eddf28ef9f6485a4ffa RC 0); check_context.sh rc0 `FROZEN 449 INTERSECTIONS 387 CELLS 665 STABS 344`; --forward rc0 `HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True`.
- 258: --model rc0 `CELLS 246 FAILURES 0`; --stabs rc0 `ZHIVYH 0`; --catalog rc0 `CELLS 246 STABS 90`; --sintaksis rc0; context.py rc0 `FROZEN 444 INTERSECTIONS 464 CELLS 246 STABS 90`. 264: --repo . rc0 `CELLS 54 FAILURES 0`.
- Регресс: gen_ci_steps.sh --check, verify_ci_parity.sh, check_ci_weights.sh, check_provodka.sh . contracts/259-fast-done-reviewer-verdikt.md — каждый rc0.
- check_sdacha: SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=900 bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run → rc0 `СДАЧА: лист зелёный (двери=3 карта=17/17 дельта=0)`.
- Зоны (git diff --stat origin/main 59620b22f; git show --name-status по коммитам): implementer b046cf052, 4dfc7c26c ⊆ {scripts/lib_fast_track.py, scripts/qualified_runners_259/**} = ЗОНА implementer; architect 456843df0 ⊆ fixtures/workshop_project/fast_done_reviewer_259/** = ЗОНА architect (contracts/ не тронут); orchestrator 59620b22f — только registry/ci-steps.tsv = ЗОНА orchestrator. Преткновений зон нет.
- Канон (атака 2а): contexts/manifest.json читается только installation_blob на HEAD установки harness (SELF_DIR-toplevel, коммит I фиксируется до чтения кандидата); кандидат репозитория не имеет пути записи в манифест; дубликат пары job/lane → rc2 NOT_DETERMINED (context_entry len>1); .probe-only не является regular source записи. Подмена source/H/рабочим деревом/PR недостижима без компрометации установки (вне модели, «НЕ ЗАЩИЩАЕТ»).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv259v3` rc0, полный вывод:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv259v3	59620b22ffbc2627e5e649519a10baccc094e8df
adversary	openai-codex/gpt-6.1-terra	allowed	Adv259v3	59620b22ffbc2627e5e649519a10baccc094e8df
```

Вердикт: FAIL — доказанный блок К-01; зелёная батарея при живом обходе сама есть часть наблюдения.
