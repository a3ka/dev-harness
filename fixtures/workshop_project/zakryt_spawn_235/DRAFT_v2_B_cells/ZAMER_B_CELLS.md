# 235 v+1 — клетки варианта (Б), draft-only

(Б)-клетки: 235 перелицовано 26, 140 откат 18 (оставлено 3), 211 мигрировано 9; без прототипа красных: 235 — 26, 140 — 18, 211 — 0; с прототипом: 0 по всем названным ключам (140 — plain); мутантов живых: 0; патч текста: проверен git apply --check на двух базах.

## Носитель и существующее

- pwd: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tefc95ffcb/m`.
- Ветка: `wip/235/n10/architect`; исходный ref проверен на `25e512fc5ac0d491b06d5ccfe48250c23b170e76`, переключение без создания ветки.
- WORKTREE доставки: `/tmp/dev-harness-verify/dev-harness-worktrees/235a1b50/wip-235-n10-architect`; работа велась не там.
- Scratch: `$PWD/.m235-scratch/clone`, SSH-клон с detached HEAD на базе; TMPDIR — `$PWD/.m235-scratch/tmp`. Production изменён только в scratch. Ни frozen-контракты, ни production-файлы дерева поставки, ни CI не входят в коммиты. Публикации и заморозки нет.
- Прочитаны живые frozen 235/1, 140/7, 211/1, 095/1, 226/2, 103/1 и их architect-зоны; использованы существующие World161, `setup`/`exercise`/`refusal`, общий reader, полный stdout/stderr и before/after. Контекст варианта (Б) — `wip/235/architect-k`, его `DRAFT_v2_B.md`, `izmerenie_B.md`, `prototype_B.patch`, `measure.py`.
- 235/reference по-прежнему выводится из закреплённых блобов `6c154ff6e2e3d26417a1911195afd04daa4070f9`, не копируется из прототипа. Вариант (Б) переносит существующие профиль/слой/workflowPaths перед closure, а трассу после closure. Читатель и реальные CLI/TS-hook сохраняются.

Обещание: профильный отказ сохраняет профильный диагноз, но ни повреждённый профиль, ни закрытый/недоступный closure-реестр не разрешают начало работы. Наблюдение — полный кортеж отказа либо точный hook JSON и неизменность состояния. Frozen-дельта ограничена приоритетом/диагнозом 235; арбитр и PROCESS-EKRANY не получают обхода.

## Выполненная миграция

235: изменён oracle 26 существующих клеток — 25 `profile-broken` и `make-station-closed`. Общая дверь ожидает полный PROFIL_NEDOSTUPEN для окончательного номера (118/761/910); make сохраняет собственный полный отказ отсутствующего профиля. Ненулевой rc без нужного текста не засчитывается. Hook требует ровно `{block:true,reason:<полная строка>}`; снимки не ослаблены.

140: из 21 миграции `25e512fc5` отменены 18 профильных. Остались только `n01-registry-dangling`, `n10-registry-dir-chmod000`, `n21-registry-regular-file` с точным `ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 140` + LF. Старые 42 связи перепривязаны к оставшимся трём входам: шесть отдельных предъявлений, два честных контроля на вход. Историческая модель 140 не выдаётся за доказательство (Б).

211: b69–b72 и b81–b85 ожидают точный `ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 211` + LF. Неизменность учёта, отсутствие занятия/mutex и успешный повтор после ремонта сохранены. Модель, прежние зависимые стабы и source.json пересобраны штатным `--sgeneriruj-staby`: 85 стабов, 91 клетка. Старый текст и усечение имеют отдельные адресные связи на каждом из девяти входов; полный прогон дал 126 связей, живых 0.

Связи всех семейств заданы в коде (`mutations`, `BINDINGS`, `STAB_VHOD`), не в патче контракта. Каталог 235: CELLS=366, MUTANTS=70, LINKS=70. В том числе полный прежний closure-first reference предъявляется отдельно каждой перелицованной клетке; пропуск closure при исправном профиле и небезопасное принятие битого профиля — отдельные мутации.

## Замер (a)/(b)

W = `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`. Имена и команды чужих шагов взяты из `registry/ci-steps.tsv`; полный argv, rc и время — `logs/results.json`. Все прогоны последовательные, в реальном scratch-клоне. Shellcheck — `/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`, Python — `/usr/bin/python3`.

| Ключ / форма | Без прототипа: rc / красных | С прототипом: rc / красных |
|---|---:|---:|
| 235, W --repo . | 1 / 26 из 366 | 0 / 0 из 366 |
| check:odin-agent-140-family-selftest, plain | 1 / 18 из 245 | 0 / 0 из 245; closure-связи 6/0 живых |
| check:d52-bootstrap-sudej-211-family-selftest | 0 / 0 из 91 (только --repo) | 0 / 0, полный --repo/--model/--stabs |
| check:context-pack-095-family-selftest | не повторялось | 0 / 0; CAUGHT=40 LIVE=0 |
| check:arch-door-profile-key-226-family-selftest | не повторялось | 0 / 0 из 954, полный CI-ключ |
| check:project-paths-103-family-selftest | не повторялось | 0 / 0, полный CI-ключ |
| 235, W --catalog | не требуется | 0; 366 клеток, 70 связей |
| 235, W --model | не требуется | 0 / 0 из 366, окончательный reference (Б) |
| 235, W --stabs | не требуется | 0; MUTANTS=70 LINKS=70 ZHIVYH=0 |
| 235, W --sintaksis | не требуется | 0 на окончательном reference |

Окончательные reference-логи: `logs-reference-final/results.json` и соседние stdout/stderr. Независимый пересчёт `python3 -B fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B_cells/summarize.py --repair-logs fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B_cells/logs-reference-final` дал 366 CELL, 70 LINK, 26 closure-first LINK; красных до 26/18/0, после — 0 в каждой форме. Адресная таблица — `cells_red_before.md`, машинная сводка с командами — `observed.json`.

**Расхождение с п.7(a) задания:** после миграции oracle 211 базовая production 235/1 уже выдаёт REESTR для этих девяти входов. Поэтому на закреплённой базе без прототипа они ЗЕЛЕНЫ, а не красны: `logs/before-211-repo.stdout`, rc 0. Прототип (Б) не меняет этот ответ при допустимом профиле. Требовать здесь девять красных означало бы исказить диагноз/оракул. Девять адресных отрицательных контролей старого текста и девять усечения красны в полном `--stabs`; это не выдаётся за красную базовую production. Остальные части задания исполнены без изменения этой базы.

Первый reference-прогон выявил четыре ложные красные клетки: перенос closure без переноса более ранней трассы оставил `нет свидетельства модели` вместо предметного отказа. Следующий полный model-прогон выявил 39 ложных красных: трасса переиспользовала и удаляла `_PP_JSON` до чтения строгих workflowPaths. Это дефекты реконструкции reference, не прототипа: product --repo уже дал 366/0. В `build.py` существующий блок трассы перенесён после closure И полного извлечения workflowPaths/sourceCanon. Адресные честные контроли `project-pack-spawn-open`, `make-station-closed`, `make-project-closed`, `unknown-make-architect-profile-broken-row` дали rc 0. Исходные неудачные model/stabs-логи сохранены в `logs/` и `logs-reference-repaired/`; окончательный повтор отделён в `logs-reference-final/`.

140 `process_ekrany_140.py` не запускался: предусмотренную UNSAFE_SESSION_ROOT защиту копии не обходили. Поэтому plain-green не объявляется полным live/CI-green этого процесса. Синтетическая семья не заменяет установку и четырёхсессионную live-приёмку.

## Артефакты и воспроизведение

- `prototype_B_on_base.patch`: git diff только двух production-файлов scratch на базе `25e512fc5`; в поставке это лишь патч, не применённый production-код.
- `contract_v2_B.patch`: git diff scratch после адресных замен строк 3/24/30/34/40/42/58/60/63/64/66 по черновику Architect235k. Остальные строки контракта не менялись.
- `contract_patch_checks.json`: настоящий `git apply --check` в двух свежих detached worktree, база `25e512fc5ac0d491b06d5ccfe48250c23b170e76` и `frozen/contracts/235/1^{commit}` — оба rc 0.
- `measure.py` воспроизводит базовые три прогона, применяет переданный прототип, затем все формы 235 и названные чужие CI-ключи. Допускает только disposable checkout ниже `$PWD/.m235-scratch`, проверяет SHA базы; не меняет исходное дерево. Ненулевой rc после прототипа не маскируется зеленью драйвера.
- `summarize.py` независимо пересчитывает фактические CELL/LINK и красные имена из stdout, а не повторяет итоговые числа батареи; выдаёт `observed.json` и адресную таблицу `cells_red_before.md`.

Для нового свободного scratch-клона на названной базе:

```bash
python3 -B fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B_cells/measure.py \
  --repo "$PWD/.m235-scratch/reproduce" \
  --output "$PWD/fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B_cells/reproduced" \
  --tmpdir "$PWD/.m235-scratch/tmp-reproduce" \
  --prototype "$PWD/fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B_cells/prototype_B_on_base.patch"
```

## Безопасность и рефлексия процесса

Небезопасных миров прототипа в прогнанной выборке не обнаружено: вся product-семья 235 зелена с полным отказом и before/after; это конечная выборка, не универсальная теорема.
Небезопасный отрицательный контроль не замаскирован профильным отказом: мутация `broken-profile-is-absent` поймана своим `unknown-sudit-arbiter-profile-broken-row`; пропуск closure при исправном профиле и все 26 возвратов closure-first также пойманы адресно. Все 70 отдельных LINK финального 235/stabs имеют rc 1, полный честный контроль — 366/0.


Ненумерованное наблюдение для переноса оркестратором в main: изменение порядка в reference требует перенести зависимый ранний блок трассы вместе с gate и сохранить lifetime общего результата resolver. Иначе честный subject остаётся зелёным, а reference ложно краснеет чужим отказом. Цена — три лишних полных reference-прогона до ремонта; источники — `logs/after-235-model.stdout`, `logs/after-235-stabs.stdout`, `logs-reference-repaired/after-235-model.stdout`; класс — конструкция эталона. Закрыто потреблением строгих workflowPaths/sourceCanon до переиспользования `_PP_JSON` трассой, с адресными честными контролями. Общий журнал А-* в wip не редактировался и номер не присваивался.
