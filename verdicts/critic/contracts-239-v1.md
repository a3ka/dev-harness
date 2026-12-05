accept
OBJECT=3362329d6ddd89e65ee747e17df3a5caacf372d1
СУД: repo=dev-harness; предмет=239; фаза=контракт v2; роль=critic; вызов=2; сессия=Crit239c; модель-план=config/agent_models.json; SHA=3362329d6ddd89e65ee747e17df3a5caacf372d1; предыдущий=verdicts/critic/contracts-239-v1.md

## Область и решение

Повтор ограничен двумя блоками v1 и последствиями дельты 058b7d926..59cee92f9: проверены целостность результата, ключ достижимой истории и связанные клетки. OBJECT отличается от 59cee92f9 только добавлением вердикта v1. Дополнительного полного поиска по неизменённым поверхностям нет. Блоки закрыты: в исправленной модели несогласованная пара stdout/digest даёт холодный расчёт; новые собственный и чужой refs на существующий недостижимый commit не инвалидируют кеш, но новый достижимый commit при прежнем tree инвалидирует. Граница contracts/239-kesh-karty-sudit.md:65 исключает полномочную совместную подмену содержимого и контрольной суммы тем же uid; это не рассматривается как случайное повреждение. Отдельная атака перестановкой пары между ключами не проведена.

## Свидетельства

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/pre_judge.sh setup --repo "$PWD" --object 3362329d6ddd89e65ee747e17df3a5caacf372d1 --subject 239 --role critic` rc 0.

`SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/239-kesh-karty-sudit.md --run` rc 0, асинхронно, 866.61 с. Сырой вывод:
```
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)
```

Атаки вызова 1 повторены по описанию, исходные скрипты недоступны. Использован `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/wip-239-critic-v2/tmp/j/attacks.py`, прочитанный в этом вызове. Каждая команда ниже выполнена из собственной копии с `TMPDIR="$PWD/tmp/j" python3 -B <путь>/attacks.py <имя>`; rc 0. `source`/`world` создают отдельные установку, Git и state, `call` использует настоящий CLI и внешний strace. До подлежащего проверке вызова сохранены ожидания потоков и состояния. Для future существующий недостижимый commit создан до cold, после warm на него поставлены отдельные собственный и чужой frozen refs; history добавляет достижимый commit с тем же tree.
```
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
empty 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
truncated 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
future 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 0
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
history 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
digest 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
drop 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
old-schema 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
unreadable 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
object 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
```

Соседняя мутация: `TMPDIR="$PWD/tmp/j" python3 -B /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/wip-239-critic-v2/tmp/j/neighbor.py` rc 0; в одноразовой копии модели сравнение SHA-256 заменено на `True`, честная неповреждённая запись продолжает попадать в кеш:
```
warm-read {'cold': 2, 'second': 0}
cache-truncated KRASNO CORRUPT_CACHE_ACCEPTED STATE_CHANGED HEAD/ledger изменены отказом карты
```

Адресные стабы автора для двух прежних атак и соседей, включая `accept-empty` и `all-refs`, присутствуют в build.py. Их полный прогон отдельно проверен в предыдущей попытке Crit239b на этом же OBJECT; сырой вывод сохранён в архивном коммите `6aee639c2f876e60cb28300bb52c97cabcba66d2`, не выдаётся здесь за новый отдельный запуск. В нём `--stabs` rc 0, `МУТАЦИИ 8 СВЯЗИ 12 ЖИВЫХ 0`, `КЛЕТКИ 16 КРАСНЫХ 0`. Живой state не использовался.

## Карта классов
К-01: чисто — setup rc 0, лист сдачи rc 0 выше.
К-02: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-03: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-04: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-05: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-06: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-07: чисто — адресные empty, truncated, future и history выше закрывают оба блока модели.
К-08: чисто — соседняя мутация digest и стабы `accept-empty`/`all-refs` выше.
К-09: чисто — повреждение и refs с достижимым соседом, адресные сценарии выше.
К-10: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-11: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-12: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-13: н/п — без изменений с вызова 1, секреты и сетевой протокол не предмет.
К-14: чисто — warm-read остаётся зелёным в соседней мутации; history-change сосед all-refs в стабе.
К-15: чисто — число клеток и связей по --stabs предыдущей попытки на том же OBJECT, см. выше.
К-16: чисто — без изменений с вызова 1, verdicts/critic/contracts-239-v1.md.
К-17: н/п — без изменений с вызова 1, продуктовая модель 188 не объявлена.
