accept
OBJECT=7c33a5c9488d2892a752073c54e73be683c8bcc0
СУД: repo=dev-harness; предмет=259; фаза=реализация v1; роль=adversary; вызов=2; сессия=Adversary259b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=7c33a5c9488d2892a752073c54e73be683c8bcc0; предыдущий=verdicts/adversary/contracts-259-impl-v1-vyzov1.md

Узкий повтор исправления И3: источник входа — `commit_verdict` в настоящем одноразовом Git-мире `world('empty-reviews')`; после коммита API обновлён `rehead`. Отклонение значения повторного самостоятельного поля OBJECT теперь даёт отказ; прежний блок закрыт. Дальнейший поиск ограничен границами того же изменённого счётчика. Синтетический мир не доказывает содержательность суда или подлинность Git identity.

## Таблица суда

| Предмет | Исход |
|---|---|
| Закрытие блока | Оба CLI: `duplicate-invalid`, пустое, проза, пробел, другое значение и CRLF-дубль — rc1 FAST_TRACK_REVIEW object, тега нет. Честные LF/CRLF — rc0, v1, аннотированный тег. |
| Поиск обхода | Адресные результаты ниже; самостоятельное поле с невалидным значением отказано, неизвестный валидный объект — rc2. Похожие, но несамостоятельные строки не являются самостоятельным полем И3. |
| Мутации | Три мутации ниже: две пойманы целевыми клетками, третья показывает остаток покрытия, не дефект честного production. |
| Регрессия | 259 repo и model 165/0; 13/13 стабов пойманы; полный список команд ниже. 258 model 246/0; все 4 двери стабов зелёные; три известные клетки норм ролей красные. |
| Зона | `git diff --name-only 481af7913 7c33a5c9488d2892a752073c54e73be683c8bcc0` rc0: production только `scripts/lib_fast_track.py`; fixtures 259 и 258 — architect; `registry/ci-steps.tsv` — orchestrator. Diff контракта 259 пуст (rc0). |
| NOT_RUN | Живой GitHub API, продуктовые репозитории, настоящее ревью модели reviewer, релиз; равенство O=H в реальном committed самоссылочном Git blob не предъявлено (замороженный контракт прямо запрещает подделку Git). |
| Остатки | Несамостоятельные строки и проверка одиночного неверного значения — К-09 и К-08 ниже; словарь фаз К-09 из вызова 1 повторно не блокируется. |

## Адресный контур

`export TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1; python3 -B tmp/j/attack.py` rc0. Каждая проба выполнена в отдельном мире и отдельно через обе CLI. `S` = shell, `L` = lib; A = rc0 stdout `v1\n`, stderr пусто, tag `tag`; R = rc1 stdout пусто, stderr shell `done: FAST_TRACK_REVIEW object\n`, lib `FAST_TRACK_REVIEW object\n`, tag отсутствует; D = rc1 stdout пусто, stderr shell `done: FAST_TRACK_REVIEW decision\n`, lib `FAST_TRACK_REVIEW decision\n`, tag отсутствует; C аналогично `carrier`; U = rc2 stdout пусто, shell stderr `NOT_IMPLEMENTED: done: NOT_DETERMINED: git\n`, lib `NOT_DETERMINED: git\n`, tag отсутствует.

| Вход | S | L |
|---|---|---|
| honest | A | A |
| crlf | A | A |
| duplicate-invalid | R | R |
| duplicate-empty | R | R |
| duplicate-prose | R | R |
| duplicate-space | R | R |
| duplicate-other | R | R |
| duplicate-crlf | R | R |
| leading-space | A | A |
| leading-tab | A | A |
| space-equals | A | A |
| lowercase | A | A |
| mixedcase | A | A |
| uppercase | R | R |
| short 39 | R | R |
| long 41 | R | R |
| tab-tail | R | R |
| nbsp-tail | R | R |
| unicode-tail | R | R |
| fenced с отдельной строкой OBJECT | R | R |
| link | A | A |
| inline после accept | D | D |
| cr-only | C | C |
| nul-prefix | A | A |
| bom-prefix | A | A |
| в дополнительной строке СУД | C | C |
| неизвестный валидный 40-hex | U | U |

Воспроизведение прежнего блока: `world.world('empty-reviews')`, прочитать `root/path`, добавить `OBJECT=invalid\n`, вызвать `h=commit_verdict(w,path,content); rehead(w,old,h)`; затем `bash scripts/done_contract.sh CARD 'fixture closure' ROOT` либо `python3 -B scripts/lib_fast_track.py done --repo ROOT --card CARD --reason 'fixture closure'`, проверяя `git -C ROOT cat-file -t refs/tags/<world.TAG>`. Для каждой CLI нужен свежий мир. `world`, `commit_verdict`, `rehead`, `CARD`, `TAG` берутся из `fixtures/workshop_project/fast_done_reviewer_259`.

ОСТАТОК: зрительно похожие несамостоятельные `OBJECT` и строки с NUL/BOM не интерпретируются как поле; К-09; ловец reviewer при предмет-сверке. ОСТАТОК: словарь фаз строки СУД не ограничен; К-09; ловец architect/reviewer, как в вызове 1.

## Независимые мутации

`python3 -B tmp/j/mutations.py` rc0: каждая мутация в копии, на `--repo . --case lib/<имя>`, затем исходный код восстановлен; каждый запуск с отдельным TMPDIR.

- `re.findall(r'^OBJECT=([0-9a-f]{40})$', text, re.M)` вместо счёта всех значений: `duplicate-object-{invalid,empty,prose,space}` каждый rc1 проверки, `RED RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0`, `v1`; `empty-reviews` и `crlf` каждый rc0 GREEN. Реальный стаб `regex-object-count` также пойман.
- Удаление `fullmatch`: `duplicate-object-{empty,prose,space}` каждый rc0 GREEN, `SUBJECT_RC 1`; соседи `empty-reviews`, `crlf` тоже rc0 GREEN. Отдельный `python3 -B tmp/j/single.py` на этой мутации: единственное значение empty/prose/space — rc2 `NOT_DETERMINED: git`, без тега; валидное — rc0 `v1`, тег. ОСТАТОК: именно эти клетки дубликатов не различают удаление проверки значения; К-08, ловец architect (адресная клетка одиночного невалидного значения). При честном коде отдельно проверенные неверные одиночные uppercase/39/41/хвостовые значения дают rc1. Это замечание к тесту, не FAIL production.
- `len(objects) != 1` → `< 1`: `duplicate-object-{invalid,empty}` каждый rc1 проверки, `RED RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0`, `v1`; `empty-reviews`, `crlf` каждый rc0 GREEN.

## Регрессия

Перед каждым запуском свежий `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; тяжёлые команды последовательно. B=`bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`; V=`python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py`; F=`bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh`.

| Команда | rc и наблюдение |
|---|---|
| B --repo . | 0 CELLS 165 FAILURES 0 |
| B --model | 0 CELLS 165 FAILURES 0 |
| B --stabs | 0 ZHIVYH 0, все 13 NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| B --catalog | 0 CELLS 165 STABS 13 |
| B --sintaksis | 0 |
| B --installation | 0 HISTORICAL_BASE RC 0 |
| python3 -B fixtures/workshop_project/fast_done_reviewer_259/context.py | 0 FROZEN 447 INTERSECTIONS 372 CELLS 165 STABS 13 |
| bash fixtures/workshop_project/fast_done_reviewer_259/hygiene.sh | 0 5/5 |
| V --door repo-1, repo-2, model-1, model-2 | каждый 0 AUTHOR_FAILURES [] |
| V --partitions | 0 model=165/2 repo=165/2 suite-258=246/4 STABS_259 13 STABS_258 90 |
| F --model | 0 CELLS 246 FAILURES 0 |
| V --door suite-258-1, -2, -3, -4 | каждый 0 ZHIVYH 0 AUTHOR_FAILURES [] |
| F --repo . --case norms | 1 RED NORMS_MISSING |
| F --repo . --case route-five-steps | 1 RED NORM_MISSING |
| F --repo . --case reviewer-real-test | 1 RED NORM_MISSING |
| F --repo . --case done-green; отдельно scope-safe | каждый 0 GREEN |

Три красные 258-клетки — известные ожидающие уставной замены ролей, не новый блок. `git checkout -- fixtures/` rc0; `git diff --name-only -- scripts/lib_fast_track.py` rc0 и пусто после мутаций. Проверка нагрузки перед каждым этапом: load1 <24, диск <85%; при load1 25.30 серия приостановлена до 21.16 и продолжена. Проверки собственных временных корней после тяжёлых команд: пусто, кроме F --model 258, оставившего каталоги ниже; системный /tmp не очищался.

Собственные остатки F --model (полные пути):
/tmp/tmph5n1t2g6/launch258-j5n0uhvi
/tmp/tmph5n1t2g6/launch258-z4f__i0j
/tmp/tmph5n1t2g6/launch258-6nyzvi0_
/tmp/tmph5n1t2g6/launch258-ilmy2cct
/tmp/tmph5n1t2g6/launch258-isfjt_5o
/tmp/tmph5n1t2g6/launch258-eu582gsj
/tmp/tmph5n1t2g6/launch258-3nieus18
/tmp/tmph5n1t2g6/launch258-d89pvt6e
/tmp/tmph5n1t2g6/launch258-89b0gszt
/tmp/tmph5n1t2g6/launch258-xsb1o092
/tmp/tmph5n1t2g6/launch258-bjb0xedm
/tmp/tmph5n1t2g6/launch258-dxyq24ck
/tmp/tmph5n1t2g6/launch258-7muhae7t
/tmp/tmph5n1t2g6/launch258-l64aotoe
/tmp/tmph5n1t2g6/launch258-iqwsenas
/tmp/tmph5n1t2g6/launch258-aq2e9tlv
/tmp/tmph5n1t2g6/launch258-sevtaqze
/tmp/tmph5n1t2g6/launch258-hws5nz58
/tmp/tmph5n1t2g6/launch258-a4lkvkis
/tmp/tmph5n1t2g6/launch258-lt96slgx
/tmp/tmph5n1t2g6/launch258-9el29kyt
/tmp/tmph5n1t2g6/launch258-cclvbe15
/tmp/tmph5n1t2g6/launch258-0kkyjepi
/tmp/tmph5n1t2g6/launch258-7v1106sb
/tmp/tmph5n1t2g6/launch258-0n0m89bo
/tmp/tmph5n1t2g6/launch258-ni6geyaz
/tmp/tmph5n1t2g6/launch258-1bxhpa17
/tmp/tmph5n1t2g6/launch258-hm51w_p5
/tmp/tmph5n1t2g6/launch258-nhgsud_h
/tmp/tmph5n1t2g6/launch258-ybaa96jh
/tmp/tmph5n1t2g6/launch258-i_a8vjb_
/tmp/tmph5n1t2g6/launch258-q6jjz5cc
/tmp/tmph5n1t2g6/launch258-n13lq1os
/tmp/tmph5n1t2g6/launch258-7k2116pq
/tmp/tmph5n1t2g6/launch258-e0gs50ok
/tmp/tmph5n1t2g6/launch258-x7ih1k_u
/tmp/tmph5n1t2g6/launch258-i0z3ssth
/tmp/tmph5n1t2g6/launch258-j_7tut9l
/tmp/tmph5n1t2g6/launch258-zh_hfp7y
/tmp/tmph5n1t2g6/launch258-5edr4px1
/tmp/tmph5n1t2g6/launch258-htm9xlmm
/tmp/tmph5n1t2g6/launch258-b85q878p
/tmp/tmph5n1t2g6/launch258-unwrpa65
/tmp/tmph5n1t2g6/launch258-ezg758kp
/tmp/tmph5n1t2g6/launch258-gg76wmlf
/tmp/tmph5n1t2g6/launch258-zjp_5fdk
/tmp/tmph5n1t2g6/launch258-j2atylve
/tmp/tmph5n1t2g6/launch258-jsoxqn2n
/tmp/tmph5n1t2g6/launch258-xzulfhl7
/tmp/tmph5n1t2g6/launch258-wgr_z3ds
/tmp/tmph5n1t2g6/launch258-uvrs_nfy
/tmp/tmph5n1t2g6/launch258-2ja1pg6t
/tmp/tmph5n1t2g6/launch258-1wlqupm_
/tmp/tmph5n1t2g6/launch258-jvfyl53r
/tmp/tmph5n1t2g6/launch258-gjryfrxv
/tmp/tmph5n1t2g6/launch258-3dgp8pgf
/tmp/tmph5n1t2g6/launch258-0nmxixw0
/tmp/tmph5n1t2g6/launch258-7jiw34wo
/tmp/tmph5n1t2g6/launch258-86agbkh5
/tmp/tmph5n1t2g6/launch258-plw1hw7t
/tmp/tmph5n1t2g6/launch258-jfqbw2hs
/tmp/tmph5n1t2g6/launch258-v4o7c57x
/tmp/tmph5n1t2g6/launch258-8xoc9389
/tmp/tmph5n1t2g6/launch258-e4jmek2s
/tmp/tmph5n1t2g6/launch258-cvdpom1w
/tmp/tmph5n1t2g6/launch258-780pif84
/tmp/tmph5n1t2g6/launch258-i8kl_cgd
/tmp/tmph5n1t2g6/launch258-m7n2s9ky
/tmp/tmph5n1t2g6/launch258-8t6n6_h8
/tmp/tmph5n1t2g6/launch258-n1u0yvxg
/tmp/tmph5n1t2g6/launch258-f0h4fv_z
/tmp/tmph5n1t2g6/launch258-ac5p8o_7
/tmp/tmph5n1t2g6/launch258-q6zi1wbj
/tmp/tmph5n1t2g6/launch258-1cxub29j
/tmp/tmph5n1t2g6/launch258-jrcolytw
/tmp/tmph5n1t2g6/launch258-a0i5xg10
/tmp/tmph5n1t2g6/launch258-309rgqr8
/tmp/tmph5n1t2g6/launch258-dwpnkdgd
/tmp/tmph5n1t2g6/launch258-ojr6j27e

## Границы модели угроз

Подделка Git author/PATH/Git/GitHub, скомпрометированный reviewer и TOCTOU — вне обещания; ловец владелец/архитектурный обзор. Бессодержательный accept и пустой продуктовый тест — ловцы reviewer/реальный CI. Скрытые изменения с полным откатом — ловец reviewer/владелец. Криптографическое самоссылочное O=H и релиз harness-stable — ловец consultant. Это не защитные утверждения проверенного кода.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary259b`, rc0, полный вывод:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary259b	7c33a5c9488d2892a752073c54e73be683c8bcc0
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary259b	7c33a5c9488d2892a752073c54e73be683c8bcc0
```
