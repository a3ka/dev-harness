accept
OBJECT=4436d516189292fdbe831838926bba21cbae8ade
СУД: repo=dev-harness; предмет=254; фаза=контракт v2; роль=critic; вызов=1 (узкий, v2); сессия=Crit254v2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=4436d516189292fdbe831838926bba21cbae8ade; предыдущий=нет

## Решение

Один узкий суд дельты по R-0924 и решению арбитра; это не полный суд v1 и не accept реализации. Основание поиска — новая граница И3 и её совместимость с неизменённой батареей. `contracts/254-stend-avto.md:33,424,442`: исключение ограничено успешным promote, последующим отказом записи публикации и отказом компенсационного promote прежней пары. Фазовые отказы, отдельная БД, запрет преждевременной публикации, одиночный отказ при доступной компенсации и И5 сохранены. К-16 включает возможность недоступности после discard, отсутствие гарантии автоматического восстановления следующим tick и ручное восстановление; ловец live/консультант назван. До enable консультант и оператор согласуют обнаружение рассогласования и восстановление. К-08 и К-12 в контракт не добавлены, как требует ограничение полномочий.

`git log --format='%h %an|%cn %s' 3d43e3cc7..4436d5161` — rc0, два коммита architect f4c9e2700 и implementer 4436d5161. `git diff 3d43e3cc7 f4c9e2700 --stat` и полный diff — rc0, один файл контракта, 3 вставки и 1 удаление: И3, предпосылка enable, К-16. `git show -s --format=full f4c9e2700` — rc0, единственная строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` начинается с первой колонки и совпадает с заданием. `git diff f4c9e2700 4436d5161` — rc0, только Python-комментарий о слотах и соответствующий текст README; executable-код не изменён. `git show 0255499ec:verdicts/arbitration/predmet-254-otkaz-kompensacii.md` — rc0, п.1 и строка риска сопоставлены с дельтой и словом R-0924 в задании.

Проверена область клеток: `fixtures/workshop_project/stend_avto_254/regressions.py:15-21,73-112` вводит один отказ записи и сохраняет четыре снимка; `adapter.py:24-39` при этих настройках успешно компенсирует старую пару. В каталоге нет клетки, которая задаёт отказ и записи, и компенсации и при этом требует сохранения старого active. Стаб отсутствия компенсации измеряет отсутствие вызова при доступном adapter, а не отказ самого adapter. Батарея не противоречит границе К-16; двойной отказ батареей не доказан.

## Проверено

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 4436d516189292fdbe831838926bba21cbae8ade --subject 254 --role critic` — rc0, OBJECT и ветка wip/254/critic совпали.
- `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` — rc0, OK.
- `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` — rc0.
- `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` — rc0, ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 4.
- `python3 -B fixtures/workshop_project/stend_avto_254/context.py` — rc0, FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0.
- `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --catalog` — rc0, CELLS 40 STABS 39.
- `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo .` — rc0, CELLS 40 FAILURES 0, LIVE_ORACLE_STABS 13 ZHIVYH 0.
- `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --installation` — rc0, INSTALL_FILES 15 FAILURES 0.

Три последние команды исполнены последовательно в `env -i` с PATH станции, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=$PWD/tmp, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800 и SDACHA_BUDZHET_SEK=2700. Первоначальный fetch без origin дал rc128; origin добавлен по заданию, fetch и checkout OBJECT — rc0. Первоначальная форма создания tmp без абсолютного cwd отклонена Н-85, повтор с абсолютным cwd разрешён.

## Карта классов

К-01: чисто — check_spec_ready и check_provodka rc0; сдаточный лист в этом узком вызове целиком не запускался.
К-02: чисто — вход R-0924 в задании и арбитраж п.1.
К-03: чисто — context.py rc0, MISSING 0 EXTRA 0.
К-04: чисто — вход diff в зонах и вердикт v1; иное без изменений.
К-05: чисто — вход приёмочные команды и вердикт v1; команды без изменений.
К-06: чисто — вход вердикт v1; семантика отказа среды не менялась.
К-07: чисто — --repo . rc0, --installation rc0.
К-08: чисто — вход regressions.py и вердикт v1; адресная проверка двойного отказа не заявлена.
К-09: чисто — вход вердикт v1; грамматика входов не менялась.
К-10: чисто — вход regressions.py:73-112, отдельные ожидаемые снимки.
К-11: чисто — вход вердикт v1; свидетель батареи не менялся.
К-12: чисто — вход вердикт v1; оракул формата не менялся.
К-13: чисто — вход вердикт v1; гарантия И5 не менялась.
К-14: чисто — вход diff батареи; новых запрещающих предикатов нет.
К-15: чисто — --catalog rc0 CELLS 40, --repo rc0 CELLS 40 FAILURES 0.
К-16: чисто — вход И3, К-16, R-0924 и решение арбитра п.1.
К-17: чисто — вход вердикт v1; станционная обвязка, архитектурная модель не менялась.

## Непроверенное и чего недостаёт для freeze

Реальная --live, Docker/PG/browser и включение станции не запускались; нужны обязательная живая приёмка и согласование консультанта с оператором до enable/done. Это отдельные условия, а не следствие синтетического accept. Этот узкий суд не повторял весь сдаточный лист, --model, --stabs и прочие неизменённые поверхности. Запись HANDOFF именно этого вызова в доступном дереве не найдена; оркестратору требуется материализовать и сверить счёт и фактическую модель до использования вердикта. Для freeze остаются остальные обязательные машинные двери и подписи, применимые к v2; этот вердикт их не заменяет. Контракт также сам требует строку плана до freeze.

## Модельный след

`config/agent_models.json`: critic → apex-sol → @gpt-terra → openai-codex/gpt-6.1-terra; autoFallback допускает @glm. `bash scripts/models_actual.sh --tsv --bind --session Crit254v2` — rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit254v2	4436d516189292fdbe831838926bba21cbae8ade
critic	openai-codex/gpt-6.1-terra	allowed	Crit254v2	4436d516189292fdbe831838926bba21cbae8ade
```
