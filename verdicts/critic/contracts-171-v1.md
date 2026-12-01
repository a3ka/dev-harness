accept
OBJECT=32a5f33d70ce7b200c947c38a6bcd37a3a80a9c6
СУД: repo=dev-harness; предмет=171; фаза=v1; роль=critic; вызов=единственный узкий по SANKCIJA владельца (R-0323); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit171f; предыдущий=FAIL Crit171e; исключение=SANKCIJA 2026-11-30 10:52Z на OBJECT 32a5f33d7

Санкция и START: `zamok/uchet.jsonl:106-107`, точный OBJECT и scope совпадают. `bash scripts/models_actual.sh --tsv --bind --session Crit171f` rc 0, две одинаковые строки `critic openai-codex/gpt-6.1-terra allowed Crit171f 32a5f33d70ce7b200c947c38a6bcd37a3a80a9c6` (TSV); окончательную запись модели-факт и независимости осуществляет оркестратор. Автор всех пяти коммитов после базы — architect. Проверены исправление блока Crit171e и зависимый регресс, не новый полный суд; контракт и reference.py не изменены. Арбитраж Arb171 и предыдущие вердикты прочитаны.

СОВЕТ contracts/171-odin-klass-povtor-klassa-nahodki.md:21 — запись прежнего резерва `registry/closed-without-done.tsv:41` остаётся пакету freeze оркестратора по слову владельца.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; precision rc 0
К-02: чисто — без изменений с Crit171e; вход R-0308/R-0310 и контракт
К-03: чисто — без изменений с Crit171e; вход frozen 192/193/208/229
К-04: чисто — census rc 0, MISSING=0; дельта в зоне architect
К-05: чисто — без изменений с Crit171e; вход раздел приёмки и команды
К-06: чисто — вход: новые клетки сравнивают RESULT_RC и точные потоки, недоступность отдельно
К-07: чисто — --model rc 0, 43/43; --stabs rc 0
К-08: чисто — --stabs rc 0, 28 адресных связей
К-09: чисто — --stabs rc 0: четыре регистровые и две misplaced-связи; зависимый регресс ниже
К-10: чисто — вход: probe сравнивает rc, stdout, stderr, HEAD и ledger
К-11: чисто — без изменений с Crit171e; вход ожидаемые значения probe и байты ledger
К-12: чисто — вход: Path.is_relative_to в неизменённой модели, новые адресные мутации
К-13: н/п — без изменений с Crit171e; секреты не предмет
К-14: чисто — --model rc 0: честные receipt и nested-receipt в обоих профилях
К-15: чисто — --catalog: 43 клетки, 20 стабов, 28 связей
К-16: чисто — без изменений с Crit171e; обычный риск и прежняя граница доверия
К-17: н/п — без изменений с Crit171e; продуктовая архитектурная модель не заявлена

## Последовательные двери

`TMPDIR=/tmp/dev-harness-verify`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Следующие команды запускались строго последовательно, включая дочерние двери листа:

```
$ bash scripts/check_precision_gate.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md
OK
precision rc=0
$ python3 fixtures/workshop_project/klass_nahodki_171/context.py
FROZEN_ZONE_ROWS=2433 OVERLAPS=165 MISSING=0
census rc=0
$ bash scripts/check_consumers.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md
consumers rc=0
$ SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/171-odin-klass-povtor-klassa-nahodki.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
precritic rc=0
$ bash scripts/check_sdacha.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md --run
СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=1)
sdacha rc=0
```

## Батарея и атаки

`W=bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`; команды `W --model`, `W --stabs`, `W --catalog`, `W --sintaksis`, `W --repo .` выполнялись последовательно с указанной средой. Сырой вывод:

```text
KLETKI=43 ZELENYE=43 KRASNYE=0
model rc=0
KLETKI=43 ZELENYE=43 KRASNYE=0
POIMAN no-stop repeat RESULT_RC
POIMAN same-subject-counts same-subject RESULT_RC
POIMAN clean-is-block clean RESULT_RC
POIMAN accept-is-fail accept RESULT_RC
POIMAN foreign-repo-counts foreign-repo RESULT_RC
POIMAN arbiter-blocked arbiter RESULT_RC
POIMAN receipt-any-author wrong-author RESULT_RC
POIMAN receipt-any-scope wrong-scope RESULT_RC
POIMAN receipt-any-class wrong-class RESULT_RC
POIMAN wrong-diagnosis repeat RESULT_DIAG
POIMAN receipt-any-path off-path-receipt RESULT_RC
POIMAN receipt-any-path project-off-path-receipt RESULT_RC
POIMAN receipt-prefix-path prefix-dir-receipt RESULT_RC
POIMAN receipt-prefix-path prefix-file-receipt RESULT_RC
POIMAN receipt-prefix-path project-prefix-dir-receipt RESULT_RC
POIMAN receipt-prefix-path project-prefix-file-receipt RESULT_RC
POIMAN receipt-case-insensitive-path case-title-receipt RESULT_RC
POIMAN receipt-case-insensitive-path case-upper-receipt RESULT_RC
POIMAN receipt-case-insensitive-path project-case-title-receipt RESULT_RC
POIMAN receipt-case-insensitive-path project-case-upper-receipt RESULT_RC
POIMAN receipt-parts-anywhere misplaced-component-receipt RESULT_RC
POIMAN receipt-parts-anywhere project-misplaced-component-receipt RESULT_RC
POIMAN prejudge-unwired prepare RESULT_DIAG
POIMAN precritic-unwired precritic RESULT_DIAG
POIMAN spawn-unwired spawn-wiring RESULT_DIAG
POIMAN arbiter-prepare-blocked prepare-arbiter RESULT_DIAG
POIMAN behind-off-by-one behind-equal RESULT_STDOUT
POIMAN behind-constant behind-above RESULT_STDOUT
STABS=20 BINDINGS=28 ZHIVYH=0
stabs rc=0
CELLS=43 STABS=20 BINDINGS=28
catalog rc=0
SYNTAX rc=0
sintaksis rc=0
KRASNO repeat CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO same-subject CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO clean CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO accept CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO foreign-repo CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO other-session CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO outside-section CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO arbiter CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO off-path-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-off-path-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO prefix-dir-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO prefix-file-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO nested-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-prefix-dir-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-prefix-file-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-nested-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO case-title-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO case-upper-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO misplaced-component-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-case-title-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-case-upper-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-misplaced-component-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO wrong-author CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO wrong-scope CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO wrong-class CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO uncommitted-receipt CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO wrong-evidence CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO prepare RESULT_DIAG 'ОТКАЗ: VETKA_NET_LOKALNO\nлокальной ветки wip/363/architect нет: /home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tec9902c39/m/tmp/klass171-t7hixtnt/worlds/29/repo\n' != 'ОТКАЗ: ODIN_KLASS К-06\n'
KRASNO precritic RESULT_DIAG 'использование: pre_critic.sh [--repo R] <отн-путь-контракта>\n' != 'ОТКАЗ: ODIN_KLASS К-06\n'
KRASNO spawn-wiring RESULT_RC 0!=1; stdout='PUSCHEM Judge363 repo/363 (sudja/critic)\n'; stderr='ПРЕДУПРЕЖДЕНИЕ: RABOCHEGO_NET: предмет 363: рабочего START в учёте нет\n'
KRASNO behind-below CAPABILITY_ABSENT orch-tablo --behind
KRASNO behind-equal CAPABILITY_ABSENT orch-tablo --behind
KRASNO behind-above CAPABILITY_ABSENT orch-tablo --behind
KRASNO behind-layer CAPABILITY_ABSENT orch-tablo --behind
KRASNO behind-invalid CAPABILITY_ABSENT orch-tablo --behind
KRASNO behind-absent CAPABILITY_ABSENT orch-tablo --behind
KRASNO ledger-broken CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO prepare-arbiter CAPABILITY_ABSENT использование:
KRASNO repeat-reviewer CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO repeat-adversary CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KRASNO project-paths CAPABILITY_ABSENT scripts/lib_klass_nahodki.py
KLETKI=43 ZELENYE=0 KRASNYE=43
repo rc=1
```

Отдельный replay всех 43 клеток против точной мутации Crit171e, мутации `parts` и собственной соседней мутации `parent.name`: `env PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp/dev-harness-verify python3 critic171_replay_tmp.py`, процесс rc 0; скрипт создавал и удалял миры внутри собственной копии, настоящий Git. Каждая мутация заменяет в материализованной модели единственную исходную операцию `Path(path).is_relative_to(Path(verdict_dir) / 'arbitration')`, соответственно на `str(path).lower().startswith(str(Path(verdict_dir) / 'arbitration').lower() + '/')`, `'arbitration' in Path(path).parts`, `Path(path).parent.name == 'arbitration'`; затем `probe.cells(dest, probe.CASES, worlds)` прогоняет все входы. Сырой вывод:

```text
KRASNO case-title-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KRASNO case-upper-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KRASNO project-case-title-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KRASNO project-case-upper-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KLETKI=43 ZELENYE=39 KRASNYE=4
casefold failures= [('case-title-receipt', 'RESULT_RC'), ('case-upper-receipt', 'RESULT_RC'), ('project-case-title-receipt', 'RESULT_RC'), ('project-case-upper-receipt', 'RESULT_RC')]
KRASNO misplaced-component-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KRASNO project-misplaced-component-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KLETKI=43 ZELENYE=41 KRASNYE=2
parts failures= [('misplaced-component-receipt', 'RESULT_RC'), ('project-misplaced-component-receipt', 'RESULT_RC')]
KRASNO nested-receipt RESULT_RC 1!=0; stdout=''; stderr='ОТКАЗ: ODIN_KLASS К-06\n'
KRASNO project-nested-receipt RESULT_RC 1!=0; stdout=''; stderr='ОТКАЗ: ODIN_KLASS К-06\n'
KRASNO misplaced-component-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KRASNO project-misplaced-component-receipt RESULT_RC 0!=1; stdout=''; stderr=''
KLETKI=43 ZELENYE=39 KRASNYE=4
parent-name failures= [('nested-receipt', 'RESULT_RC'), ('project-nested-receipt', 'RESULT_RC'), ('misplaced-component-receipt', 'RESULT_RC'), ('project-misplaced-component-receipt', 'RESULT_RC')]
replay rc=0
```

Все прежние 37 клеток честной модели зелёные. Точное отличие исходного блока закреплено четырьмя связями; новый предикат проверяющего не введён, честные прямые и вложенные пути проходят в обоих профилях. Набор демонстрирует именованные регрессы, не доказывает эквивалентность произвольных реализаций: остаток и ловцы reviewer/CI названы Arb171. `pre_judge.sh verdict` в собственной копии — rc 0, `VERDICT_BRANCH=wip/171/critic`.
