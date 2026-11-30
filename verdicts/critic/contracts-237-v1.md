accept
OBJECT=3a7991fc7dec82e5d669bd2cfd69d779e6a18831
СУД: репо=dev-harness; предмет=237; фаза=контракт; роль=critic; вызов=1 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit237

## Решение

Блокирующих нарушений не обнаружено. Приёмка 5–6 честно cognitive-only: ПРОВОДКА проверяет доставку, а не действия; срок, невозврат и неполнота атаки названы остатком с ловцами. Это не гарантия фактического карантина за 30 минут. Запрет charter/zones/frozen сформулирован по свойству, а не только по именам ключей; при недоступности зелёного ленда обход не разрешён. 071 и 218 не ослабляются. Полномочие на готовый role-дифф и подтверждение риска — отдельные вопросы владельцу, не строка разрешения архитектора.

СОВЕТ contracts/237-krasnyj-main.md:57 — проверка паритета отвергает непредметную причину «карантин, ХОЗЯИН: issue 237»: rc 1, `FAIL псевдопричина у исключения ... причина обязана называть, что мешает исполнять пункт в CI`. Предметная причина «батарея даёт предметный отказ в CI, ремонтирует задача issue 237» принята rc 0. Контракт уже требует именно предметную причину; полезно сохранить этот пример при будущей операции.

## Проверки

Предмет — закоммиченный OBJECT, автор architect, одна авторская дельта поверх d18e3e3c9. Запуск 1 передан заданием; фактическая модель и учётная запись суда подлежат сверке оркестратором по трассе до материализации. В доступном HEAD HANDOFF запись этого запуска не обнаружена; живой state и замок не читались и не менялись.

Одноразовые клоны с собственным .git, TMPDIR вне клонов. `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 bash scripts/check_sdacha.sh . contracts/237-krasnyj-main.md --run` → rc 0, `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=0)`. `bash scripts/pre_critic.sh --repo . contracts/237-krasnyj-main.md` → rc 0, `КРИТИК: дверь зелёная`. `bash scripts/check_provodka.sh --grammar . contracts/237-krasnyj-main.md` → rc 0; полный `check_provodka` до implementer → rc 1, `проводка: норма-строка не найдена в role-файле: roles/orchestrator.md`.

При двух одновременных прогонах precision и pre_critic с общим TMPDIR возникли ошибки отсутствующих временных файлов lib_zones; этот результат precision не использую как свидетельство; повтор с отдельным TMPDIR: `bash scripts/check_precision_gate.sh . contracts/237-krasnyj-main.md` → rc 0, `OK`. Указанные лист и pre_critic завершились rc 0; лист исполнялся до столкновения.

Карантин реально активного `check:threat-model-selftest`, единственного покрытия npm-ключа, в экспериментальном клоне: перед изменением матрицы `gen_ci_steps.sh --check` → rc 1, `gen_ci_steps: дрейф блока JOBS — побайтовое расхождение с генерацией из реестра`; `--write` → rc 0, `--check` → rc 0; `check_ci_weights.sh` → rc 0, `ok: веса по замеру: 142 ключей`. `verify_ci_parity.sh .` без исключения → rc 1, `FAIL скрипт «check:threat-model-selftest» есть в приёмке, но отсутствует в CI и не объявлен исключением`. С предметной причиной и хозяином → rc 0, `расхождений: 0`. После восстановления строки и удаления исключения `--write` → 0, `--check` → 0, weights → 0, parity → 0. Проба показывает механизм, не соблюдение срока.

`python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` → rc 0, сырой существенный вывод:
```text
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT missing-snapshot rc=2 expected=2
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT highest-own-version-anchor -> own-highest-frozen rc=1 expected=1 RED
CONTEXT equal-date-annotated rc=1 expected=1
CONTEXT boundary-mutant -> equal-date-annotated rc=0 expected=0 RED
CONTEXT later-date-annotated rc=0 expected=0
CONTEXT boundary-mutant -> later-date-annotated rc=1 expected=1 RED
CONTEXT boundary-equivalent rc=0 expected=0 (equal/later)
CONTEXT numeric-highest-frozen rc=1 expected=1 SOURCE=frozen/contracts/000/1000
CONTEXT lexical-version-comparison -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT lexical-version-max -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT truncate-one-digit -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT truncate-two-digits -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT truncate-three-digits -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT string-pad-two -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT version-width-max -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT numeric-version-equivalent -> numeric-highest-frozen rc=1 expected=1
CONTEXT own-highest-in-snapshot rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 8 STABY 12 EKVIVALENTY 3 ZHIVYH 0
```

Собственная мутация в одноразовом клоне: в `context_world.py` заменить существующее условие фильтра `if snapshot is not None and int(created) > snapshot:` на `if False:`; затем та же команда `python3 -B .../context_freeze.py` → rc 1. Сырой вывод:
```text
CONTEXT before-freeze RED rc=1
Traceback (most recent call last):
  File "…/context.py", line 87, in <module>
    main()
  File "…/context.py", line 82, in main
    raise RuntimeError('CONTRACT_OVERLAPS_INCOMPLETE')
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
mutant rc=1
```
Пути scratch сокращены многоточием; состояние создаётся самой батареей настоящим Git. Мутация повторяет документированную причину Н-472: чтение будущих frozen-refs. Отдельной батареи/stabs 237 нет по предмету Ш-7; универсальная проверка не заявлена. Сведения Н-472/Н-473 прочитаны из объекта 067973e77; вопрос int-формы оставлен владельцу, а не выдан за исправленный 237.

## Карта классов

К-01: чисто — вход: сдаточный лист, pre_critic и грамматика ПРОВОДКИ выше.
К-02: чисто — вход: R-0348 и Н-472/Н-473 объекта 067973e77; sourceCanon не объявлен.
К-03: чисто — вход: 071 и 218, запрет обхода И5.
К-04: чисто — вход: зоны архитектора и implementer и frozen-пересечения в контракте.
К-05: чисто — вход: приёмка 1–4 и cognitive-only 5–6 с ловцами.
К-06: чисто — вход: И7 и missing-snapshot rc 2 выше.
К-07: чисто — вход: живой эксперимент карантина и восстановления выше.
К-08: чисто — вход: различение доставки ПРОВОДКОЙ и фильтра снимка мутацией выше; действия явно cognitive-only.
К-09: чисто — вход: И2–И7, предметный отказ, исключения и честная граница снимка.
К-10: чисто — вход: И7 сравнивает rc, stdout, stderr и эффект; И2–И5 называют артефакты.
К-11: чисто — вход: И6 фиксирует ожидания до субъекта, CI и ленд внешние свидетели.
К-12: чисто — вход: существующие Git, генератор, паритет и ПРОВОДКА; новых оракулов нет.
К-13: н/п — секретный канал или новая выдача секретов не вводятся.
К-14: чисто — вход: равная дата и эквивалентная граница в выводе context_freeze выше.
К-15: чисто — вход: 75 деклараций и восемь клеток в выводе context_freeze; Н-472 отмечено переданным замером.
К-16: чисто — вход: обычный класс предложен владельцу, уставные защиты исключены, остатки и ловцы названы.
К-17: н/п — станционные нормы, продуктовая модель 188 не объявлена.
