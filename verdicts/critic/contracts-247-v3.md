accept
OBJECT=89dd1b2a2fc390d0a82a1243ae3c71542b19cb86
СУД: repo=dev-harness; предмет=247; фаза=контракт v3; роль=critic; вызов=2 (узкий, v3, после FAIL Crit247v3); сессия=Crit247x; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=89dd1b2a2fc390d0a82a1243ae3c71542b19cb86; предыдущий=verdicts/critic/contracts-247-v3.md (FAIL Crit247v3, К-03; ветка wip/247/critic-v3)

## Решение

Предыдущий К-03 закрыт: contracts/247-done-nechislovye-metki-vyzova.md:55,64 разрешают читать kind/carrier/role для записей numeric-conflict и сохраняют запрет для нечисловых записей. Соседнее состояние: при одинаковых blob/call, но отличающихся carrier или role два реестра теперь могут различаться дверью; нечисловая запись по-прежнему не даёт такого расширения. Сверены также §Существующее, миграция, И6 и оба пересечения: ограничение по виду записи согласовано. Адресный числовой допуск ссылается на 255 И1–И4 и требует полный blob, буквальные carrier/role и call номера explicit/legacy имени; совпадающие числа идут без реестра. Дельта не изменяет оставшиеся инварианты и приёмку 247. Прочие встреченные ограничения относятся к прежнему нечисловому предмету либо к прочим проверкам, не к запрету адресного исключения 255.

СОВЕТ contracts/247-done-nechislovye-metki-vyzova.md:55 — после freeze v3 дверь done 255 потребует v3 как последний frozen; суд и freeze 255 отдельны.

## Карта классов

К-01: чисто — три двери ниже rc 0.
К-02: чисто — вход задания и 255 И1–И4.
К-03: чисто — предыдущий блок и дельта frozen/2 → OBJECT, рассмотрены выше.
К-04: чисто — две изменённые строки ПЕРЕСЕЧЕНИЕ по разрешению R-0959; остальные зоны без изменений.
К-05: без изменений с вызова 1.
К-06: без изменений с вызова 1.
К-07: без изменений с вызова 1.
К-08: без изменений с вызова 1.
К-09: без изменений с вызова 1.
К-10: без изменений с вызова 1.
К-11: без изменений с вызова 1.
К-12: без изменений с вызова 1.
К-13: без изменений с вызова 1.
К-14: без изменений с вызова 1.
К-15: без изменений с вызова 1.
К-16: чисто — diff модели угроз и И1: сохранён нечисловой режим, ограничен числовой.
К-17: без изменений с вызова 1.

## Проверено

- `git log --format='%h %an|%cn' origin/main..HEAD` rc 0: 89dd1b2a2 architect|architect и перенесённый 80a317294 critic|critic. `git diff HEAD~1 HEAD --stat` rc 0: один файл контракта, 11 вставок и 9 удалений. `git show -s --format=full HEAD` rc 0: четыре строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ первой колонкой называют путь контракта и v3, адресуют R-0934/R-0943, R-0953, R-0955 и R-0959.
- `git diff 'frozen/contracts/247/2^{commit}' HEAD -- contracts/247-done-nechislovye-metki-vyzova.md` rc 0: версия, §Существующее, строка миграции, §Граница, И1, И5, И6, сопутствующая оговорка модели угроз и два адресных пересечения; изменений иных мест нет. Оговорка модели угроз вытекает из согласования с §Граница и И1.
- `git show origin/wip/255/architect-a:contracts/255-done-chislovaja-metka-protivorechit-imeni.md` rc 0: сверены И1–И4. Поиск ограничений `единственн|ТОЛЬКО|только|вне blob/call` в контракте и чтение контекста выполнены; противоречия предыдущему блоку не найдено.
- `bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md` rc 0; `bash scripts/check_provodka.sh --grammar . contracts/247-done-nechislovye-metki-vyzova.md` rc 0; `bash scripts/check_threat_model.sh . contracts/247-done-nechislovye-metki-vyzova.md` rc 0.
- `python3 -B fixtures/workshop_project/done_metki_247/context.py --snapshot` rc 0, MISSING 0; `python3 -B fixtures/workshop_project/done_metki_247/context.py` rc 1, MISSING 23. В отдельном временном worktree внутри собственной копии на origin/main 70f5cea33 та же программа rc 1, MISSING 23; не результат дельты. Временный worktree удалён.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 89dd1b2a2fc390d0a82a1243ae3c71542b19cb86 --subject 247 --role critic` rc 0.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit247x` rc 0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit247x	89dd1b2a2fc390d0a82a1243ae3c71542b19cb86
critic	openai-codex/gpt-6.1-terra	allowed	Crit247x	89dd1b2a2fc390d0a82a1243ae3c71542b19cb86
```

## Граница суда и freeze

Узкий повтор по предыдущему К-03 и последствиям адресной дельты; реализация, независимый суд 255 и тяжёлые батареи не проверялись. `check_sdacha.sh --run` по заданию не требовался; freeze не запускался. Для freeze остаются штатные двери и действия оркестратора; этот accept относится только к названному OBJECT.
