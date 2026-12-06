accept
OBJECT=e097fa886d8a4a298fea69da4644990564275356
СУД: repo=dev-harness; предмет=241; фаза=контракт v1; роль=critic; вызов=2; сессия=Crit241b; модель-план=config/agent_models.json; SHA=e097fa886d8a4a298fea69da4644990564275356
Фактическая модель: openai-codex/gpt-6.1-terra; предыдущий: FAIL 0823934dd; предел 2. `models_actual.sh --tsv --bind --session Crit241b` и `check_sud_model.sh --verdict critic --trace tmp/j/trace.tsv --object e097fa886d8a4a298fea69da4644990564275356 --session Crit241b --assigned-model openai-codex/gpt-6.1-terra` — rc0, модель допустима.

## Закрытие К-07

Сравнены cde2cb932 и OBJECT и дельта-лист. При unchanged installation в старом утверждении origin тоже менялся; теперь contracts/241-sh7-b-check-zones-istorija.md:71,89,97 явно различают только installation и новые теги bare origin без доставки. `scripts/lib_registry.sh:65-102` сравнивает имена frozen-тегов remote и локальных refs; `scripts/check_zones.sh:442-452` при missing-remote отказывает rc1 до чтения зон; `scripts/lib_zones.sh:264-270` тоже не принимает неполный реестр. На настоящем отдельном bare origin, закреплённой installation и неизменном локальном Git/файловом снимке `TMPDIR="$PWD/tmp/j" bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --origin-transition` — rc0:
```
ORIGIN_TRANSITION history-origin-future-tags FIRST 0 SECOND 1 EXPECTED 1 FIRST_EXPECTED True MISSING_REMOTE True
OK history-origin-future-tags rc=1 expected=1 EFFECT=True
ORIGIN_TRANSITION fresh-origin-future-tags FIRST 1 SECOND 1 EXPECTED 1 FIRST_EXPECTED True MISSING_REMOTE True
OK fresh-origin-future-tags rc=1 expected=1 EFFECT=True
KLETKI 2 KRASNYH 0
```
Это закрывает исходный класс без утверждения SECOND 0 для изменённого origin. В evidence строки SECOND 0 относятся к красным мутациям, не честной модели.

## Проверки и атаки

`TMPDIR="$PWD/tmp/j" SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/241-sh7-b-check-zones-istorija.md --run` — rc0, `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=1)`. Официальный лист исполнил catalog, syntax, model, stabs, context, проводку, precision, spec и ceilings. Отдельно `B --repo .` (B — bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh, TMPDIR как выше) — rc1, `KLETKI 18 KRASNYH 7`, адресные исторические RED, ожидаемая дореализационная краснота.

`TMPDIR="$PWD/tmp/j" python3 -B "$PWD/tmp/j/critic_attack.py"` — rc0; disposable clone с отдельной .git, закреплённый CLI и отдельные Git-миры. False ниже означает пойманную мутацию, True — честного соседа:
```
RESULT head-only {'fresh-parent-zone': False, 'fresh-inside': True}
RESULT per-number {'history-zone': False, 'history-zone-other-values': True}
RESULT all-warning {'fresh-zone': False, 'history-zone': True}
RESULT all-block {'history-zone': False, 'fresh-zone': True}
RESULT registry-ignored {'history-origin-future-tags': False, 'history-zone': True}
RESULT registry-green {'fresh-origin-future-tags': False, 'fresh-zone': True}
```
per-number здесь фактически запрет пути `plans/outside.md`, не проверка каждого возможного номера. HEAD-only заменяет ancestry на `c != HEAD`; свежий родитель был rc0 вместо rc1. Игнорирование реестра дало FIRST 0 SECOND 0 без missing-remote, возврат rc0 после диагноза — FIRST 1 SECOND 0 с missing-remote. Оба распознаны на переходе, соответствующий полный реестр остаётся честным соседом.

`TMPDIR="$PWD/tmp/j" python3 -B "$PWD/tmp/j/window_attack.py"` — rc0, отдельный клон: подмена ancestry проверкой даты, all-warning в смешанном окне и на поддельном tracking-ref:
```
RESULT age {'fresh-zone': False, 'history-zone': True}
RESULT mixed {'mixed-zone': False, 'empty-window': True}
RESULT tracking {'stale-tracking-ref': False, 'fresh-inside': True}
```

`TMPDIR="$PWD/tmp/j" python3 -B "$PWD/tmp/j/dag_attack.py"` — rc0, отдельный клон, настоящий merge и rename; кортеж = (rc, диагноз вне зоны, предупреждение):
```
DAG fresh-merge HONEST (1, True, False) HEAD_ONLY (0, True, True)
DAG history-merge HONEST (0, True, True) HEAD_ONLY (0, True, True)
DAG fresh-rename HONEST (1, True, False) HEAD_ONLY (1, True, False)
DAG other-author HONEST (0, False, False) HEAD_ONLY (0, False, False)
```
Последний автор agent-y не объявлен в зоне, действующий check_zones его пропускает (`check_zones.sh:1264-1267`); это не свидетель свежего проверяемого автора. Поэтому отдельно `TMPDIR="$PWD/tmp/j" python3 -B "$PWD/tmp/j/foreign.py"` — rc0, объявленный в зоне orchestrator и свежий outside:
```
honest rc 1 FAIL True WARNING False
all-warning rc 0 FAIL False WARNING True
```

СОВЕТ contracts/241-sh7-b-check-zones-istorija.md:88 — merge и rename атакованы выше отдельно, но не являются именованными клетками 18-клеточной батареи; при честном production это остаток тестирования, не FAIL по testFinding=residual. Ловец — reviewer реализации: проверить сохранение прежних batched Git-потоков на этих DAG. Возраст атакован одним порогом, а не исчерпывающим пространством значений.

## Карта классов

К-01: чисто — официальный check_sdacha --run rc0, включая форму и двери; setup ниже.
К-02: чисто — contracts/241:12,15,17,75–81: R-0589, только B, источник и критерий.
К-03: чисто — contracts/241:33–63; source.json и context.py, context в сдаточном листе rc0; старые клетки заменяются разделяющими парами.
К-04: чисто — `git show origin/wip/241/architect-b:contracts/241-sh7-b-check-zones-istorija.md` rc0, зоны architect/implementer/orchestrator и пересечения; context и precision в листе rc0.
К-05: чисто — contracts/241:91–105: команды и rc для до/после, формы и сдачи.
К-06: чисто — probe.py:75–82,248–332: ошибки snapshot/runtime поднимаются как NOT_IMPLEMENTED rc2; отдельная поломка runtime в этом вызове не исполнялась.
К-07: чисто — --origin-transition rc0, обе пары FIRST/SECOND выше; полный реестр history/fresh даёт 0/1.
К-08: чисто — --stabs в официальном сдаточном листе rc0; отдельные мутации выше с честными соседями.
К-09: чисто — входы смешанного окна, пустого окна, tracking, merge, rename и двух авторов выше; остаток клеток указан советом.
К-10: чисто — probe.py:174–244 сравнивает полные rc/stdout/stderr, файлы, refs, индекс и incr-кеш; --origin-transition EFFECT=True.
К-11: чисто — probe.py:188–232: до кандидата сохранены baseline и ожидаемый результат; installation BASE и отдельный bare origin.
К-12: чисто — context, syntax и precision через сдаточный лист rc0; зоны читает штатный lib_zones, Git DAG — настоящий Git.
К-13: н/п — предмет не вводит чтение или вывод секретов.
К-14: чисто — stabs в сдаточном листе rc0; выше перечислены честные соседи каждой адресной мутации.
К-15: чисто — catalog в листе rc0; B --repo . rc1, 18 клеток и 7 RED; --origin-transition 2/0.
К-16: чисто — contracts/241:5,124–132: обычный класс, ограничения и ловцы; неизвестный origin не даёт исторического освобождения.
К-17: н/п — станционный Git-аудит, продуктовая модель 188 не объявлена (contracts/241:6).

## Среда

`pre_judge.sh setup` на wip/241/critic-b дал rc1 JUDGE_BRANCH_MISMATCH; разрешённый заданием повтор на временной wip/241/critic при том же OBJECT дал rc0. Перед коммитом verdict-gate вызывается на этой временной ветке; сам вердикт коммитится на wip/241/critic-b. Новых frozen-текстов, production, двери A и C дельта архитектора не меняет. Не проверены все возможные значения авторов/номеров и все формы DAG; HEAD-only не различён на выбранном историческом merge или свежем rename, что не скрыто выше.
