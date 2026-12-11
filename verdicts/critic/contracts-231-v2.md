accept
OBJECT=6e845287b32434f467c6c4049c0d31cca03b1754
СУД: repo=dev-harness; предмет=231; фаза=контракт v2; роль=critic; вызов=1; сессия=Crit231a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=6e845287b32434f467c6c4049c0d31cca03b1754

Полный вызов 1/2, предыдущий вердикт 231 на эту версию отсутствует. Судится дельта 231 поверх 7da48e7da, не отдельный предмет 224. Граница И4 и сохранение остальных обязательств названы в contracts/231-sovmestimost-doski-224.md:42,57; отрицательные registered numbered/phase и legacy mismatch предъявляются через общий адаптер 224. Доказанного блокирующего нарушения не установлено.

СОВЕТ contracts/231-sovmestimost-doski-224.md:69 — закреплённый набор адаптера содержит только review-варианты 247 и не включает готовую `hotfix-kept-adversary` клетку миграции stable/16. Остаток теста: адресно предъявить её вместе с рисковым миром; ловец — architect батареи, reviewer реализации. Само отсутствие клетки не доказывает дефекта production.

## Проверено

Все тяжёлые команды последовательно, env -i с PATH, HOME=tmp/h, TMPDIR=tmp/t, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=tmp и указанным в задании пином shellcheck; абсолютные пути tmp под собственной копией.

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 6e845287b32434f467c6c4049c0d31cca03b1754 --subject 231 --role critic` — rc 0.
- `bash scripts/check_sdacha.sh "$PWD" contracts/231-sovmestimost-doski-224.md --run` при SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 — rc 0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=2)`. Сдатчик проверил все девять заявленных кодов, включая --repo, --model, --stabs и обе адресные дельта-команды; он скрывает их предметный вывод, поэтому здесь не приписывается отдельно наблюдённый сырой вывод каждой клетки.
- `bash scripts/pre_critic.sh contracts/231-sovmestimost-doski-224.md` в той же среде и с теми же бюджетами — rc 0, `КРИТИК: дверь зелёная`.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/231-sovmestimost-doski-224.md` — rc 0, `OK`.
- `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --catalog` — rc 0: прежние 130 клеток, 33 стаба, 86 связей; EXCEPTION247 17 клеток, 3 стаба, 4 связи, в том числе no-registry-lookup → hit-review, prefix-match → prefix-blob-review и numbered-allowed → обе numbered-клетки. Привязка проверена в коде exception247.py, не по прозе.
- `git rev-parse origin/wip/231/critic origin/wip/224/architect-b` — оба 6e845287b32434f467c6c4049c0d31cca03b1754; запись HANDOFF на origin/wip/011/s1/orchestrator называет этот вызов и OBJECT. Действующий конфиг модели и фактический след соответствуют роли.

## Атаки

Своя соседняя мутация: в honest-модели закреплённого 247 снимка удалена существующая сверка legacy call с declared до обработки поколения, заменой условия на `if false; then`; вход — зарегистрированный legacy-phase-mismatch-review. Команда `env -i ... python3 -B "$PWD/tmp/j/attack.py"` — rc 0. Сырой вывод:
```
HONEST
HONEST legacy-phase-mismatch-review GREEN  RAW_RC 1 
MUTANT
MUTANT legacy-phase-mismatch-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
RESULT 0 1
```

Реальный Git, одноразовый клон под tmp/j: до и после добавления annotated `frozen/contracts/231/999999` и чужого `frozen/contracts/999/999999` на HEAD, оба также опубликованы в локальный bare origin; SHA снимка, входы и субъект неизменны. Команда `env -i ... python3 -B "$PWD/tmp/j/ref_attack.py"` — rc 0. Снимок выбирается точным SHA, а не датой тега, поэтому пограничного сравнения creatordate у него нет. Сырой вывод:
```
BEFORE rc 0 
EXCEPTION247 hit-review GREEN  RAW_RC 0 
EXCEPTION247 miss-other-blob-review GREEN  RAW_RC 1 
EXCEPTION247 no-record-review GREEN  RAW_RC 1 
EXCEPTION247 prefix-blob-review GREEN  RAW_RC 1 
EXCEPTION247 call-mismatch-review GREEN  RAW_RC 1 
EXCEPTION247 plain-marker-review GREEN  RAW_RC 1 
EXCEPTION247 no-origin-review GREEN  RAW_RC 1 
EXCEPTION247 worktree-registry-review GREEN  RAW_RC 1 
EXCEPTION247 subject-registry-review GREEN  RAW_RC 1 
EXCEPTION247 duplicate-key-registry GREEN  RAW_RC 1 
EXCEPTION247 numeric-review GREEN  RAW_RC 0 
EXCEPTION247 numbered-marker-review GREEN  RAW_RC 1 
EXCEPTION247 numbered-phase-marker-review GREEN  RAW_RC 1 
EXCEPTION247 explicit-marker-review GREEN  RAW_RC 0 
EXCEPTION247 legacy-phase-mismatch-review GREEN  RAW_RC 1 
EXCEPTION247 numbered-numeric-review GREEN  RAW_RC 0 
EXCEPTION247 numbered-phase-numeric-review GREEN  RAW_RC 0 

AFTER rc 0 
EXCEPTION247 hit-review GREEN  RAW_RC 0 
EXCEPTION247 miss-other-blob-review GREEN  RAW_RC 1 
EXCEPTION247 no-record-review GREEN  RAW_RC 1 
EXCEPTION247 prefix-blob-review GREEN  RAW_RC 1 
EXCEPTION247 call-mismatch-review GREEN  RAW_RC 1 
EXCEPTION247 plain-marker-review GREEN  RAW_RC 1 
EXCEPTION247 no-origin-review GREEN  RAW_RC 1 
EXCEPTION247 worktree-registry-review GREEN  RAW_RC 1 
EXCEPTION247 subject-registry-review GREEN  RAW_RC 1 
EXCEPTION247 duplicate-key-registry GREEN  RAW_RC 1 
EXCEPTION247 numeric-review GREEN  RAW_RC 0 
EXCEPTION247 numbered-marker-review GREEN  RAW_RC 1 
EXCEPTION247 numbered-phase-marker-review GREEN  RAW_RC 1 
EXCEPTION247 explicit-marker-review GREEN  RAW_RC 0 
EXCEPTION247 legacy-phase-mismatch-review GREEN  RAW_RC 1 
EXCEPTION247 numbered-numeric-review GREEN  RAW_RC 0 
EXCEPTION247 numbered-phase-numeric-review GREEN  RAW_RC 0 

EQUAL True
```

## Карта классов
К-01: чисто — check_sdacha --run и pre_critic, rc 0.
К-02: чисто — вход: R-0891 п.6 задания и адресная дельта И4.
К-03: чисто — вход: 231/1, переход 224 v3 и сохранение 181/1 Д1.
К-04: чисто — вход: зоны контракта, дельта 231 и общий адаптер предка 224.
К-05: чисто — вход: команды приёмки контракта и сдаточный лист.
К-06: чисто — вход: exception247.py фиксирует снимок и при отсутствии выдаёт NOT_IMPLEMENTED.
К-07: чисто — вход: --model в сдаточном листе rc 0; отдельная модель снимка прошла 17 клеток до/после тегов.
К-08: чисто — вход: --stabs в сдаточном листе rc 0; собственная мутация legacy mismatch красна.
К-09: чисто — вход: каталог exception247 и numbered/phase/mismatch соседи; остаток adversary назван советом.
К-10: чисто — вход: 247 suite сравнивает раздельные трубы, annotated tag и HEAD.
К-11: чисто — вход: ожидания и hash фиксируются в make_world до запуска субъекта.
К-12: чисто — вход: schema validate_std и пинованный оракул 247.
К-13: н/п — новых секретов и каналов вывода нет.
К-14: чисто — вход: explicit hit и числовые numbered соседи зелёные в опыте.
К-15: чисто — --catalog rc 0: 130/33/86 и 17/3/4.
К-16: чисто — вход: И4 и модель угроз, класс рисковый.
К-17: н/п — станционная дверь, не продуктовая архитектура 188.

## Модельный след
`bash scripts/models_actual.sh --tsv --bind --session Crit231a` — rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit231a	6e845287b32434f467c6c4049c0d31cca03b1754
critic	openai-codex/gpt-6.1-terra	allowed	Crit231a	6e845287b32434f467c6c4049c0d31cca03b1754
```

## Не проверено и что необходимо для freeze
Отдельный прогон production-предъявления с сохранением его сырого вывода не выполнялся: rc проверен сдатчиком, который вывод подавляет. Реализация ещё не судилась. Для freeze остаются независимый accept/заморозка зависимого 224 v3, оформление слова владельца и прочие штатные механические условия; этот accept относится только к указанному OBJECT, не заменяет их.
