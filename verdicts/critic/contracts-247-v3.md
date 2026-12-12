FAIL
OBJECT=0dcccd0efc7c5cd0eef8faf4198841693a854a06
СУД: repo=dev-harness; предмет=247; фаза=контракт v3; роль=critic; вызов=1 (узкий, v3); сессия=Crit247v3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=0dcccd0efc7c5cd0eef8faf4198841693a854a06; предыдущий=нет

## Блок

БЛОКИРУЕТ contracts/247-done-nechislovye-metki-vyzova.md:55, contracts/247-done-nechislovye-metki-vyzova.md:66 — новая граница требует читать и буквально сверять `kind`, `carrier`, `role`, а неизменённый И5 запрещает двери читать какие-либо поля записи кроме `blob/call`.
ОБЯЗАТЕЛЬСТВО: по заданию и R-0934 числовой конфликт допускается только по 255 И1–И4 и внутри 247 не должно быть противоречия после замены.
СОСТОЯНИЕ: два опубликованных реестра содержат запись с одинаковыми blob/call, но разными carrier либо role; выбран конфликтующий explicit-носитель, соответствующий только одному из них.
НАБЛЮДЕНИЕ: новая граница требует отличить результаты, тогда как И5 запрещает двери читать различающее поле. Обе нормы одновременно выполнить нельзя. Закрывающее свойство: согласовать область прежнего запрета чтения полей с адресным числовым режимом, сохранив прежний нечисловой режим и полномочную границу изменения frozen; при необходимости полномочие на затронутую строку решается установленным порядком.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-03

## Карта классов

К-01: чисто — три двери в разделе «Проверено», rc 0.
К-02: чисто — вход задания R-0934 и 255 И1–И4, кроме блока К-03.
К-03: блок — противоречие И5 новой границе.
К-04: чисто — diff frozen/2 и OBJECT: зоны не менялись.
К-05: н/п — адресная текстовая замена без изменения команд.
К-06: н/п — батарея вне узкого суда.
К-07: н/п — батарея вне узкого суда.
К-08: н/п — батарея вне узкого суда.
К-09: н/п — батарея вне узкого суда.
К-10: н/п — батарея вне узкого суда.
К-11: н/п — батарея вне узкого суда.
К-12: н/п — батарея вне узкого суда.
К-13: н/п — секреты не затронуты.
К-14: н/п — новые тестовые предикаты не предъявлены.
К-15: чисто — diff frozen/2 и OBJECT: счётные утверждения не менялись.
К-16: чисто — diff frozen/2 и OBJECT: риск неизменён, оговорка границы соответствует 255.
К-17: н/п — станционная дверь, продуктовая архитектура не объявлена.

## Проверено

- `git log --format='%h %an|%cn%n%B' origin/main..0dcccd0efc7c5cd0eef8faf4198841693a854a06` rc 0: один коммит `0dcccd0ef architect|architect`; его строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` в первой колонке называет путь 247 и v3, R-0934.
- `git diff origin/main OBJECT --stat` rc 0: 42 файла, а не ожидаемый один. Причина: origin/main уже сдвинулся на `1e6b2597d3508300d24c095d94509e727d60bc51` после базы кандидата `7498c3e5ae44008e331c659dc99f6818ef83dc53`; `git diff OBJECT^ OBJECT --stat` rc 0: один файл 247. Это расхождение базы зафиксировано, не приписывается авторской дельте.
- `git diff frozen/contracts/247/2^{commit} OBJECT -- contracts/247-done-nechislovye-metki-vyzova.md` rc 0: только версия, §Граница, И1, сопутствующая строка модели угроз. Вне дельты И5 оставляет блок выше.
- `git show origin/wip/255/architect-a:contracts/255-done-chislovaja-metka-protivorechit-imeni.md` rc 0: сопоставлены И1–И4; совпадающие числа 247 не зависят от реестра; адресный конфликт ссылается на 255 и требует полный blob, буквальные kind/carrier/role/call и explicit/legacy.
- `bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md` rc 0; `bash scripts/check_provodka.sh --grammar . contracts/247-done-nechislovye-metki-vyzova.md` rc 0; `bash scripts/check_threat_model.sh . contracts/247-done-nechislovye-metki-vyzova.md` rc 0.
- `python3 -B fixtures/workshop_project/done_metki_247/context.py` rc 1, MISSING 23; `python3 -B fixtures/workshop_project/done_metki_247/context.py --snapshot` rc 0, MISSING 0. Та же live-команда в отдельной копии на origin/main `1e6b2597d` rc 1, MISSING 23: не следствие адресной дельты.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 0dcccd0efc7c5cd0eef8faf4198841693a854a06 --subject 247 --role critic` rc 0. Первый `pre_judge.sh verdict` rc 1: не было раздела карты; раздел добавлен.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit247v3` rc 0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit247v3	0dcccd0efc7c5cd0eef8faf4198841693a854a06
critic	openai-codex/gpt-6.1-terra	allowed	Crit247v3	0dcccd0efc7c5cd0eef8faf4198841693a854a06
```

## Граница суда и freeze

Это узкий суд текстовой замены, не полный пересмотр реализации и не суд контракта 255. Тяжёлые батареи и `check_sdacha.sh --run` не запускались по заданию; производство и freeze не запускались. До freeze требуется устранение блока и обязательный accept на исправленный OBJECT; также применяются прочие существующие двери freeze. СОВЕТ contracts/247-done-nechislovye-metki-vyzova.md:55 — после freeze v3 дверь done 255 потребует v3 как последний frozen; суд и freeze 255 отдельны.
