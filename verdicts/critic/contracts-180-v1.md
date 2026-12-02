accept
OBJECT=6144e00e4a69eaa3e8e91a10d175ad54cba7c9f8
СУД: repo=dev-harness; предмет=180; фаза=контракт v1 (НОВЫЙ предмет VERDICT-SESSII-PROFIL — дефект двери verdict_sessii: каталог вердиктов по профилю проекта; слово владельца V-0081/R-0479 через консультанта m3679; затравка c2478996f заменена architect'ом целиком); роль=critic; вызов=1/2 (первый круг критика нового предмета; предмет заведён после 2026-10-24: быстрый процесс roles/critic.md §Быстрый-процесс, эффективная политика судей criticCalls=2, onExhaustion=arbiter; frozen-тегов нет — класс риска и пины по дереву OBJECT); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit180a; модель-факт=openai-codex/gpt-6.1-terra (по назначению реестра critic; подтверждается трассой models_actual --bind --session Crit180a — сверка ведущей сессии после старта); SHA=6144e00e4a69eaa3e8e91a10d175ad54cba7c9f8; предыдущий=нет (первый круг); исключение=нет. Независимость (роли): автор — Architect180 (architect, openai-codex/gpt-6.1-sol); судья — роль critic; fallback не объявлен; совпадение модели отказа не даёт (контракт 166).

## Находки

Блокирующих находок нет. Входы и границы контракта, в том числе существующий резолвер и отказ битого профиля, сопоставлены с кодом. Сдача запущена целиком и совпала по rc с заявленной. Модель не объявляется реализацией.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; check_provodka --grammar rc 0; check_precision_gate rc 0.
К-02: чисто — вход: контракт, задание Crit180a и строка HANDOFF; sourceCanon не объявлен, боль атрибутирована письму.
К-03: чисто — вход: действующие вызовы verdict_sessii, формы 167/229/233 и объявленный регресс в критерии.
К-04: чисто — вход: зоны контракта, затрагиваемый scripts/zamok_predmeta.sh; check_precision_gate rc 0.
К-05: чисто — вход: И1–И5 и команды раздела приёмки.
К-06: чисто — вход: probe.py обрабатывает исключения инфраструктуры rc 2; профильные отказные клетки --stabs rc 0.
К-07: чисто — вход: настоящий Git и profile_resolver в probe.py; --stabs полный честный контроль rc 0.
К-08: чисто — --stabs rc 0, 19 стабов и 37 связей; собственные две мутации ниже.
К-09: чисто — вход: 53 клетки каталога, legacy/project/defaults/custom, ошибки профиля и аутентичности.
К-10: чисто — вход: exercise сравнивает rc/stdout/stderr, append-only RELEASE и holder, а не только маркер.
К-11: чисто — вход: ожидание и исходные байты ledger/holder сохранены родителем до вызова двери.
К-12: чисто — вход: штатный project_paths_resolve, настоящий Git и json.loads.
К-13: н/п — секретные входы и наружные секретные строки предметом не вводятся.
К-14: чисто — --stabs rc 0: каждому мутанту предъявлен честный сосед до связей.
К-15: чисто — --catalog rc 0: CELLS=53 STABS=19 LINKS=37; production rc 1: CELLS=53 KRASNYE=19.
К-16: чисто — вход: обычный класс, утверждённый V-0081/R-0479, модель угроз контракта.
К-17: н/п — станционный ремонт существующей двери, продуктовая модель 188 не объявлена.

## Свидетельство атак

`bash scripts/models_actual.sh --tsv --bind --session Crit180a` rc 0: `critic openai-codex/gpt-6.1-terra allowed Crit180a 6144e00e4a69eaa3e8e91a10d175ad54cba7c9f8` (две одинаковые строки). Автор коммита — architect; запись HANDOFF совпадает.

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/180-verdict-sessii-profil.md --run` rc 0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)`.

`bash scripts/check_precision_gate.sh . contracts/180-verdict-sessii-profil.md` rc 0: `OK`. `bash scripts/check_provodka.sh --grammar . contracts/180-verdict-sessii-profil.md` rc 0, вывод пуст.

`bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --repo .` rc 1: `CELLS=53 KRASNYE=19`. Красны project-accept, project-impl-fail, project-vyzov, project-critic-sol, project-reviewer, project-adversary, project-environment, project-round-spent, project-root-decoy, profile-broken, profile-directory, profile-dangling, profile-layer-missing, profile-unreadable, project-custom-path, project-defaults-path, project-alternate-subject, project-environment-round, project-remote-only.

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --stabs` rc 0: `CELLS=53 KRASNYE=0`, `STABS=19 LINKS=37 ZHIVYH=0`. Неправильные пути ловят any-path/project-suffix-decoy, project-prefix-decoy, project-nested-decoy и configured-root-decoy/project-root-decoy; ошибку fallback — silent-invalid и silent-resolve-failure; отсутствие строки среды — block-without-proof и no-command.

Свои мутации честного контроля в одноразовом каталоге `tmp/critic180-zdb6zjld/subject`; вызов `python3 -B tmp/critic180_attack.py`, rc 0. Скрипт построил control через `reference.snapshot`, после чего последовательно заменил разрешённый vbase на `.harness/verdicts` и заменил только оба git pathspec на корневой `verdicts/$dir/`. Сырой предметный вывод:
```
ATTACK hardcode-path COMMAND bash .../red_verdict_sessii_profil_180.sh --repo .../tmp/critic180-zdb6zjld/subject --case project-custom-path rc 1
KRASNO project-custom-path RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-custom-path prichina=obryv_bez_verdikta\n' err=b'' expected=verdikt_zakommiten
CELLS=1 KRASNYE=1
ATTACK name-only COMMAND bash .../red_verdict_sessii_profil_180.sh --repo .../tmp/critic180-zdb6zjld/subject --case project-accept rc 1
KRASNO project-accept RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-accept prichina=obryv_bez_verdikta\n' err=b'' expected=verdikt_zakommiten
CELLS=1 KRASNYE=1
```

Проверка refs: `python3 -B tmp/critic180_refs.py` rc 0 в одноразовом `git clone --shared` на OBJECT; до и после добавления refs/tags/frozen/contracts/180/999, refs/tags/frozen/contracts/999/999 и refs/remotes/origin/future-verdict: `bash .../red_verdict_sessii_profil_180.sh --model --case project-accept` rc 0, вывод в обоих случаях:
```
ZELENO project-accept 
CELLS=1 KRASNYE=0
IDENTICAL True
```
Проверен один вход модели; отдельное сравнение эффектов и равной creatordate тегов не выполнялось. Временные скрипты и миры удалены. Реализация после freeze, соседний регресс после реализации и живой проектный rollout не проверялись.
