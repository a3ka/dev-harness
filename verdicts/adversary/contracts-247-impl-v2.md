accept
OBJECT=9b4812ca404276c1ac22f715af781e8c03982ae6
СУД: repo=dev-harness; предмет=247; фаза=реализация v2; роль=adversary; вызов=2 (узкий, v2); сессия=Adversary247b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=9b4812ca404276c1ac22f715af781e8c03982ae6; предыдущий=verdicts/adversary/contracts-247-impl-v1.md

## Основание и дельта

Независимый scoped-повтор после v2, не новый полный исследовательский суд: блокирует доказанное нарушение обязательства на OBJECT, а не зелёная мутация сама по себе. Нового нарушения production не выявлено. `judges.policy.testFinding=residual`; честность production в части остатка дополнительно судит reviewer. SourceCanon не объявлен (контракт, контекст).

`git diff 7bfe434d4c616de20d68341f86036cb377cd9921 9b4812ca404276c1ac22f715af781e8c03982ae6 -- scripts/done_contract.sh scripts/check_spec_ready.sh scripts/check_consumers.sh fixtures/workshop_project/done_metki_247 contracts/247-done-nechislovye-metki-vyzova.md registry/karta-exceptions.json`, rc 0: изменён только контракт, добавлены строка ПОТРЕБИТЕЛЬ для check_spec_ready и строка замера census, с пустой строкой-разделителем. Production и батарея в данной дельте не изменены; дополнения не меняют инварианты и красную грамматику. `git diff --quiet frozen/contracts/247/2^{commit} 9b4812ca404276c1ac22f715af781e8c03982ae6 -- contracts/247-done-nechislovye-metki-vyzova.md`, rc 0: frozen-текст побайтово совпадает с OBJECT. `cat scripts/consumers.d/*.tsv | wc -l`, rc 0: 6.

## Проверки

`B=bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh`. Тяжёлые команды последовательно, в `env -i` с PATH, отдельными HOME/TMPDIR внутри копии, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES и PYTHONDONTWRITEBYTECODE=1; для синтаксиса VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 9b4812ca404276c1ac22f715af781e8c03982ae6 --subject 247 --role adversary`, rc 0.
- `B --repo .`, rc 0: KLETKI 24 KRASNYH 0; `B --model`, rc 0: KLETKI 24 KRASNYH 0; `B --stabs`, rc 0: контроль 24 зелёных, STABY 9 SVJAZI 10 ZHIVYH 0. `B --catalog`, rc 0: 24/9/10; `B --sintaksis`, rc 0: SINTAKSIS 12 SHELLCHECK 2.
- `fixtures/workshop_project/done_metki_247/context.py --snapshot`, rc 0: SNAPSHOT_OWNERS 135 BLOBS 135 OVERLAPS 328 DECLARED 328 MISSING 0 EXTRA 0. Это исторический snapshot, не census будущих frozen.
- `bash scripts/check_consumers.sh . contracts/247-done-nechislovye-metki-vyzova.md`, rc 0; `bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md`, rc 0; `bash scripts/check_provodka.sh --grammar . contracts/247-done-nechislovye-metki-vyzova.md`, rc 0; `bash scripts/check_threat_model.sh . contracts/247-done-nechislovye-metki-vyzova.md`, rc 0.
- Повтор опасных атак реальным CLI в синтетических Git-мирах из `B --repo .`: no-record-review, miss-other-blob-review, prefix-blob-review, call-mismatch-review и plain-marker-review — каждая GREEN с raw rc 1, ожидаемый полный CONFLICT, без тега; hit-review и hit-adversary — GREEN с raw rc 0 и annotated tag. Стаб no-registry-lookup краснится именно положительными hit-review/hit-adversary; prefix-match и call-mismatch-allowed краснятся соответствующими клетками, а не синтаксисом. Пустой реестр, отсутствие origin, повреждённый реестр и дубль также отклонены; numeric-review/numeric-adversary проходят.
- Самостоятельный `PYTHONDONTWRITEBYTECODE=1 python3 tmp/attack247.py`, rc 0, использовал `probe.make_world`/`install247`, опубликованный реестр и настоящий CLI: положительный hit-review rc 0, annotated done; числовой `вызов=4/9` при имени impl-3 — rc 1, ровно `done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md`, тегов нет. Это прежний конфликт, не расширение грамматики. Скрипт — временная проба, не часть поставки.

## ОСТАТОК К-08 — ловец architect, оценка честности reviewer

Мутация отключает только вызов JSON Schema в чтении реестра, не предмет и не тест. `PYTHONDONTWRITEBYTECODE=1 python3 tmp/schema247.py`, rc 0: `probe.suite` на байтах мутанта и всех 24 CASES выдал `SCHEMA_MUTANT KLETKI 24 KRASNYH 0`. Временная проба заменяла единственную строку `VALIDATE_STD_PINS="$__root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$__schema" "$__file" >/dev/null 2>&1 || return 0` на `: # schema validation removed`.

Независимый `PYTHONDONTWRITEBYTECODE=1 python3 tmp/attack247.py`, rc 0: корректный реестр с точным blob — честный rc 0, done-тег; тот же реестр с лишним полем `alien: 1` — честный production rc 1 с точным VERDICT_ROUND_CONFLICT, без тега; мутант rc 0 и done-тег. Проба строила `probe.make_world(home, 'hit-review')`, добавляла `alien` последней адресной записи реестра и устанавливала её через `probe.install247`. Отказ честного production демонстрирует защиту на этом входе, а не дефект production; слабость батареи остаётся в очереди architect по policy residual. Контрактные строки НЕ ЗАЩИЩАЕТ не содержат адресованных adversary остатков К-NN.

## Чего недостаёт для done / NOT_RUN

У двери нет dry-run: документированный успех ставит тег. Живой `done_contract.sh` NOT_RUN во избежание постановки done-тега; условие до него проверено по истории без модификации refs. `git merge-base --is-ancestor frozen/contracts/247/2^{commit} <CID review v1>` rc 1 (CID a69cb48470b3d47b99b18b628597d86d6b241be1), аналогично adversary v1 rc 1 (CID a4e6a170691d28fa1445355cf8473ba0f8ed6749); frozen commit 43ec934b8f08a7744ba34c441ea07dc6625a37ec. Нужны свежие accept обоих судей на v2, их штатная доставка и остальные условия done, включая публикацию миграции и done 231 проекта. Этот вердикт не самопубликуется. Живые проектные теги и данные не трогались. Не утверждается исчерпывающая проверка всех значений и окружений; повтор старых батарей 224/231/236 вне заданного scoped-регресса NOT_RUN.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary247b`, rc 0, полный вывод:

```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary247b	9b4812ca404276c1ac22f715af781e8c03982ae6
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary247b	9b4812ca404276c1ac22f715af781e8c03982ae6
```
