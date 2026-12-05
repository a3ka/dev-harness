accept
OBJECT=072921054803e1a4aa7dcbd3f9e1b3eb055ab3a4
СУД: repo=dev-harness; предмет=181; фаза=контракт v1; роль=critic; вызов=2; сессия=Crit181c; модель-план=config/agent_models.json; SHA=072921054803e1a4aa7dcbd3f9e1b3eb055ab3a4

Фактическая модель сеанса: openai-codex/gpt-6.1-terra (контекст запуска). Автор кандидата Architect181d, судит Crit181c. Предыдущий вердикт: verdicts/critic/contracts-181-v1.md. Сверка записи HANDOFF и фактического модельного трейса оркестратором остаётся условием материализации вердикта.

## Область и результат

Повтор ограничен тремя прежними блоками и последствиями дельты. М1 теперь сравнивает байты до LF с сохранением CR; обе публичные двери отказывают различным строкам, равный CRLF-сосед принят. М2 проверен с пустой дельтой и закрытием только исчезнувшего раннего блока; честный сосед закрывает поздний блок. М3: в модели первый `git log --raw --full-history -m --no-renames` собирает имена и происхождение, второй `rev-list --objects` ограничен отобранными путями; `ls-tree` в цикле по коммитам устранён. Перенос трёх клеток 204 указан в контракте; frozen не переписан.

СОВЕТ contracts/181-remont-dverej-sdachi-done.md:46 — ОСТАТОК: 181; К-08; architect, ловец reviewer. Соседняя мутация существующей операции выбора последнего FAIL (`-gt` → `-lt`) прошла все 17 map-клеток, хотя скрывает поздний отказ при двух разных вызовах. Основание поиска — закрытие прежнего К-08 и дельта М2, не новая полная атака. Вход достижим штатными последовательными коммитами двух FAIL и последующего предъявления; механизм — замена существующего численного сравнения, не искусственный запрет. При честной модели вход отказывает, поэтому по station `judges.policy.testFinding=residual` это остаток батареи, не FAIL и не утверждение production-дефекта. Свойство закрытия: тест различает ранний и поздний FAIL разных номеров и сохраняет честный закрытый сосед.

Сырой вывод (`python3 tmp/j/neighbor.py`, собственные Git-миры в scratch; rc 0; мутант в disposable installation):
```
MUTATION reverse FAIL comparison, map errors: 0
```
Все 17 строк клеток были GREEN, включая `map-late-fail-empty-delta` и `map-late-fail-early-delta`.

Сырой вывод (`python3 tmp/j/twofail.py`, rc 0): вход — настоящий Git DAG: вызов 1 FAIL с блоком К-02, вызов 2 FAIL с блоком К-03, вызов 3 accept со ссылкой на 2, дельта закрывает только К-02. Одинаковая установка кроме сравнения; публичная команда `check_sdacha.sh ROOT contracts/777-work.md --run`:
```
honest rc 1 stdout '' stderr 'ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n'
reverse-comparison rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr ''
```
Scratch-скрипты суда не поставляются; изложены операция, сценарий и результаты.

## Проверки

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 072921054803e1a4aa7dcbd3f9e1b3eb055ab3a4 --subject 181 --role critic` — rc 0; отдельная копия и scratch.
- `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/181-remont-dverej-sdachi-done.md --run` — rc 0, `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=4)`. Лист включает `--model`, `--stabs`, context и precision; согласуется с авторским rc 0.
- `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model --door map` — rc 0, `KLETKI 17 KRASNYH 0`.
- `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --stabs` — rc 0. Сырой вывод по адресным стабам:
```
map-late-fail-empty-delta RED RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr='' UNCHANGED True
map-linear-sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
STAB map-ignore-last-fail NAMED_RED True HONEST_NEIGHBOR True
map-first-crlf-lf-karta RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-first-crlf-equal-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
STAB map-normalize-first-line NAMED_RED True HONEST_NEIGHBOR True
STABY 15 ZHIVYH 0
```
- `python3 tmp/j/neighbor.py` — rc 0, 17 map-клеток зелёные после замены `-gt` на `-lt`; `python3 tmp/j/twofail.py` — rc 0, предметные rc 1 и 0 соответственно.
- Живые done 218/087 и check_sdacha 179 не запускались. Не выполнялась самостоятельная полная атака остальных неизменённых дверей и внешних refs: scoped-повтор.

## Карта классов

К-01: чисто — сдаточный лист rc 0, совпадает с заявлением автора; дельта-лист прочитан.
К-02: чисто — без изменений с вызова 1.
К-03: чисто — М3 и модель, два обхода истории вместо ls-tree на каждый коммит.
К-04: чисто — без изменений с вызова 1; precision выполнен через лист rc 0.
К-05: чисто — без изменений с вызова 1.
К-06: чисто — без изменений с вызова 1.
К-07: чисто — `--model --door map` rc 0, включая равный CRLF и несовпадающий CRLF/LF.
К-08: чисто — прежнее удаление учёта FAIL покрыто адресным стабом и двумя отрицательными входами; соседний остаток описан выше, ловец reviewer.
К-09: чисто — `--model --door map` rc 0, обе двери и два порядка LF/CRLF.
К-10: чисто — без изменений с вызова 1.
К-11: чисто — без изменений с вызова 1.
К-12: чисто — без изменений с вызова 1.
К-13: н/п — без изменений с вызова 1, секреты не предмет.
К-14: чисто — `--model --door map` rc 0, равный CRLF и merge-копия зелёные.
К-15: чисто — `--model --door map`: 17 клеток, 0 красных; лист: 9 дверей и дельта 4.
К-16: чисто — без изменений с вызова 1.
К-17: н/п — без изменений с вызова 1, продуктовая модель не объявлена.
