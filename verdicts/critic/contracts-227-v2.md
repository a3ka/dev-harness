accept
OBJECT=3e6fa05ef8e522412c95c79a9c3b2e8fc6e24725

СУД: repo=dev-harness; предмет=227; фаза=контракт v+1, механические строки 116, scoped; роль=critic; вызов=узкий единственный (санкция консультанта m2839); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit227p; модель-факт=openai-codex/gpt-6.1-terra; SHA=3e6fa05ef8e522412c95c79a9c3b2e8fc6e24725; предыдущий=verdicts/critic/contracts-227-v1.md; исключение=санкция m2839, адресное v+1 по R-0212; автор=architect, отдельная сессия. Трасса `models_actual.sh --tsv --bind --session Crit227p` rc 0: critic, openai-codex/gpt-6.1-terra, allowed, OBJECT совпадает. Запись о запуске в HANDOFF на OBJECT отсутствует; фактическую дописку в живом HANDOFF проверяет оркестратор.

Область единственного суда: только две добавленные строки ПОТРЕБИТЕЛЬ и census, их действие и неизменность исходного обязательного текста. `git diff 3e6fa05ef^ 3e6fa05ef -- contracts/227-sh5f-zashivki-otchet.md` и `git diff frozen/contracts/227/1 3e6fa05ef -- contracts/227-sh5f-zashivki-otchet.md` rc 0: одинаковые два добавления и две пустые строки; остальной текст, включая обязательства, критерий, ЗОНА/ПЕРЕСЕЧЕНИЯ и красные клетки, идентичен frozen. В теле коммита OBJECT записано адресное разрешение владельца R-0212. Повторный pre_critic и станционные пробы не запускались.

## Карта классов

К-01: чисто — вход: две механические строки и вывод check_consumers rc 0; сдаточный лист вне узкой санкции.
К-02: чисто — вход: R-0212 в теле OBJECT, diff frozen..OBJECT ровно две механические строки.
К-03: чисто — вход: diff frozen/contracts/227/1..OBJECT не меняет обязательный текст 227.
К-04: чисто — вход: diff frozen..OBJECT не меняет ЗОНА и ПЕРЕСЕЧЕНИЕ.
К-05: чисто — вход: добавленная команда check_spec_ready исполняется с rc 0; критерии без изменений.
К-06: н/п — дельта не меняет классификацию отказов среды.
К-07: чисто — check_consumers rc 0 и check_spec_ready rc 0 на OBJECT.
К-08: н/п — дельта не меняет операции модели и красные клетки 227; мутации двери 116 ниже.
К-09: н/п — дельта не меняет конформный вход отчёта.
К-10: чисто — вход: две механические строки и фактические rc обоих потребителей ниже.
К-11: н/п — дельта не меняет свидетеля батареи 227.
К-12: н/п — дельта не вводит форматный оракул.
К-13: н/п — дельта не меняет работу с секретами.
К-14: н/п — дельта не добавляет запрещающий предикат в батарею 227.
К-15: чисто — census команда выводит 6, независимо найдены шесть файлов TSV.
К-16: н/п — дельта не изменяет класс риска или модель угроз.
К-17: н/п — вход: контракт объявляет архитектуру 188 неприменимой; дельта только строки 116.

## Пробы

На OBJECT, вывод и rc:

```text
$ bash scripts/check_consumers.sh . contracts/227-sh5f-zashivki-otchet.md
rc=0
$ bash scripts/check_spec_ready.sh . contracts/227-sh5f-zashivki-otchet.md
OK
rc=0
$ cat scripts/consumers.d/*.tsv | wc -l
6
rc=0
$ find scripts/consumers.d -maxdepth 1 -type f -name '*.tsv' -printf '%f\n'
done_contract.sh__check_spec_ready_sh.tsv
lib_registry.sh__spawn_agent_sh.tsv
freeze_contract.sh__spawn_agent_sh.tsv
lib_registry.sh__check_spec_ready_sh.tsv
freeze_contract.sh__drill_contract_change.tsv
freeze_contract.sh__check_check_contract_ready.tsv
```

В одноразовом клоне внутри собственной копии заменена команда в ПОТРЕБИТЕЛЬ на `true`; затем исходный текст восстановлен из HEAD и отдельно удалена строка census. Для каждой мутации запускались те же две команды. Сырой вывод:

```text
--- true: check_consumers ---
rc=0
--- true: check_spec_ready ---
OK
rc=0
--- no census: check_consumers ---
потребители 116: замер маппинга отсутствует (контракт правит писателя scripts/done_contract.sh)
rc=1
--- no census: check_spec_ready ---
OK
rc=0
```

## Советы

СОВЕТ contracts/227-sh5f-zashivki-otchet.md:70 — дверь 116 принимает подмену команды потребителя на `true`; это ограничение существующей двери, а не дефект добавленной честной пробы. Отдельное удаление census обнаруживается check_consumers, но не check_spec_ready. Мутации и результаты приведены выше; расширение двери вне санкции этого суда.
