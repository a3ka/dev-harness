accept
OBJECT=830b2584ac5cb0cc0a8fe24095527d012ffcb121
СУД: repo=dev-harness; предмет=255; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit255a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=830b2584ac5cb0cc0a8fe24095527d012ffcb121; предыдущий=нет

## Решение

Блокирующих нарушений не установлено. Судится зафиксированный OBJECT: после origin/main три, не два коммита — orchestrator и два architect, второй исправляет лист сдачи. Изменены только форк, контракт и семья 255. Автор и судья — разные исполнители. R-0934 разрешает адресное исключение; текст И1–И5 и переходы frozen 247/3, 224/4, 231/3 согласованы по проверенной границе. Реальную миграцию данных и живой done 263 судит reviewer/orchestrator после публикации, как предусмотрено контрактом.

## Карта классов

К-01: чисто — сдаточный лист с пинованным shellcheck, rc 0; precision rc 0.
К-02: чисто — вход: R-0934 в forks/land-255-done-chislovaja-metka.md и И1–И5 контракта.
К-03: чисто — вход: frozen 247/3, 224/4, 231/3 и слово R-0934.
К-04: чисто — chk235.py rc 0 `v OK []`; git diff origin/main..OBJECT и зоны контракта.
К-05: чисто — вход: раздел приёмки контракта и девять дверей сдаточного листа.
К-06: чисто — вход: probe.py перехватывает ошибку среды как NOT_IMPLEMENTED rc2; отсутствие shellcheck дало rc2, не красную клетку.
К-07: чисто — --stabs rc0, 33 контрольные клетки; реальные Git-миры и CLI, published origin установки.
К-08: чисто — --stabs rc0, 14 стабов/17 связей; две собственные мутации ниже красные.
К-09: чисто — вход: CASES и make_world probe.py; explicit/legacy, обе роли, SANKCIJA, N/M и нечисловой сосед.
К-10: чисто — вход: suite в fixtures/workshop_project/done_metki_247/probe.py проверяет rc, обе трубы, annotated tag и HEAD.
К-11: чисто — вход: ожидание и blob вычисляются до CLI в make_world и suite, отдельные Git-миры.
К-12: чисто — сдаточный Sintaksis rc0 с validate_std и пинованным shellcheck.
К-13: н/п — новых секретных входов нет, синтетические данные.
К-14: чисто — честный equivalent-json GREEN rc0; matching-broken-registry GREEN rc0.
К-15: чисто — --stabs rc0: 14/17/0, CONTROL 33; --repo rc1: 33/9.
К-16: чисто — вход: рисковый класс и модель угроз контракта, R-0934 и буквальные поля записи.
К-17: н/п — станционная дверь, продуктовая модель не объявлена.

## Проверки и среда

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 830b2584ac5cb0cc0a8fe24095527d012ffcb121 --subject 255 --role critic` — rc0.
- `python3 -B /tmp/dev-harness-verify/orch/chk235.py 'v=830b2584ac5cb0cc0a8fe24095527d012ffcb121::contracts/255-done-chislovaja-metka-protivorechit-imeni.md'` — rc0, `v OK []`.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/255-done-chislovaja-metka-protivorechit-imeni.md` — rc0 `OK`.
- `bash scripts/check_sdacha.sh "$PWD" contracts/255-done-chislovaja-metka-protivorechit-imeni.md --run` без настройки shellcheck — rc1: на Sintaksis фактический rc2. Прямой вызов --sintaksis rc2 `VALIDATOR_MISSING: shellcheck`. Пинованный инструмент доступен по пути из evidence-sdacha.txt. С `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` та же команда — rc0 `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`. Это повторяет среду автора; сбой первого запуска — недонастроенная среда, не красная клетка.
- `B --repo .` с TMPDIR в одноразовой копии — rc1, `KLETKI 33 KRASNYH 9`: hit-review, hit-adversary, explicit-review, explicit-adversary, explained-number, sankcija-number, fraction-number, future-tags, equivalent-json получили `VERDICT_ROUND_CONFLICT`; old-nonnumeric, matching-number и matching-broken-registry зелёные. Production не изменялся.
- `B --tag-invariance` с тем же TMPDIR — rc0, сырой вывод `FUTURE_TAG_INVARIANCE SAME_RC_PIPES_HEAD_ANNOTATED_TAG`. Мир: зафиксированы ожидание и HEAD, до/после добавлены собственный frozen/contracts/255/99 и чужой frozen/contracts/888/99 в продукт и установку с публикацией тегов; обе трубы, rc, HEAD и annotated tag сравниваются. Постоянный census context.py закрепляет commit-объекты, а не срез по creatordate 223; сосед равной даты к этому census не применим.
- B — `bash fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh`.

## Сырые результаты атак

`TMPDIR="$PWD/tmp/critic255-mutations/tmp" B --stabs` (выполнена реальная команда с полным путём B) — rc0; все 33 CONTROL GREEN: положительные RAW_RC 0, отказные RAW_RC 1. Сырой вывод связей:

```text
stabs/ignore-blob/done_contract.sh wrong-blob RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/path-instead-blob/done_contract.sh changed-byte RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/any-call/done_contract.sh wrong-call RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/substitute-name-call/done_contract.sh wrong-call RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/ignore-carrier/done_contract.sh wrong-path RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/ignore-role/done_contract.sh wrong-role RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/all-numeric/done_contract.sh no-record RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/legacy-entry-numeric/done_contract.sh legacy-entry RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/skip-schema/done_contract.sh missing-owner RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/skip-schema/done_contract.sh unknown-kind-field RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/worktree-registry/done_contract.sh worktree-record RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/subject-registry/done_contract.sh subject-record RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/no-extension/done_contract.sh hit-review RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md\n'
stabs/no-extension/done_contract.sh hit-adversary RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: adversary: verdicts/adversary/contracts-777-impl-3.md\n'
stabs/no-extension/done_contract.sh explicit-review RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-v2-vyzov3.md\n'
stabs/duplicate-blob/done_contract.sh duplicate-blob RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/duplicate-json-key/done_contract.sh duplicate-key RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
STABY 14 SVJAZI 17 ZHIVYH 0
```

Собственная атака в одноразовом клоне: `python3 -B attack255.py` rc0. Скрипт импортировал probe.py 255, назначил prior.HERE и prior.make_world, взял модель и вызвал `prior.suite` на трёх отдельных мирах: (1) удалил `$1 == b && ` из существующего предиката сравнения, вход wrong-blob; (2) заменил существующий вызов validate_std json на `:`, вход missing-owner; (3) неизменённая модель, equivalent-json. `prior.suite` судит реальный CLI и предметный эффект. Полный сырой вывод:

```text
MUTANT_BLOB wrong-blob RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
MUTANT_BLOB_RED 1
MUTANT_SCHEMA missing-owner RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
MUTANT_SCHEMA_RED 1
HONEST equivalent-json GREEN  RAW_RC 0 
HONEST_RED 0
```

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit255a` rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit255a	830b2584ac5cb0cc0a8fe24095527d012ffcb121
critic	openai-codex/gpt-6.1-terra	allowed	Crit255a	830b2584ac5cb0cc0a8fe24095527d012ffcb121
```

## Не проверено

Живой done Complior-back 263 и действительные опубликованные четыре записи — до реализации и публикации недоступны; не выдаются за проверенные. Не исполнялись будущие регрессии B247/B231/B224 после реализации. Проверка не доказывает отсутствие произвольной подгонки программы под стенд; ловцы — adversary/reviewer реализации.
