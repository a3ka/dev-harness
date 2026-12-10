accept
OBJECT=e982b045109e56ea5816f719900a3c3115fbdbdf

Суд: предмет 250, critic, вызов 2/2; сессия Crit250b. Запись СУД и независимость сверяются оркестратором согласно заданию; строка учёта в копию не передана. Предыдущий FAIL сохранён побайтно из e28a44e46 в contracts-250-v1-vyzov1-fail.md. Удалённая ветка critic при fetch указывает на OBJECT и прежнего файла не содержит; история восстановлена из указанного коммита.

## Область повтора

Проверено закрытие К-09 и последствия дельты: общий разбор `zone_rows` применяется к историческому census и forward-проверке, адресное совпадение использует буквальные имя и путь. Полный поиск по неизменённым поверхностям не повторялся. Связь дополнительной атаки с дельтой — разбор многословного автора и совпадение его адресной строки.

## Проверки

Все прогоны последовательно, в `env -i` с PATH станции, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=$PWD/tmp, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800 и SDACHA_BUDZHET_SEK=2700.

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object e982b045109e56ea5816f719900a3c3115fbdbdf --subject 250 --role critic` rc0.
- `bash scripts/check_sdacha.sh "$PWD" contracts/250-perepis-ustojchivost.md --run` rc0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=1)`.
- `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` rc0, `CELLS=376 KRASNYE=0`.
- B=`bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh`: B `--model` rc0, CELLS 18 FAILURES 0; B `--stabs` rc0, STABS 4 ЖИВЫХ 0, все NAMED_RED True и HONEST_NEIGHBOR True; B `--catalog` rc0 CELLS 18 STABS 4.
- B `--repo .` rc1 CELLS 18 FAILURES 9: ровно new-overlap-declared, own-later, future-pair, author-with-space, author-with-space-declared, author-unicode, author-unicode-declared, multi-path-unicode, multi-path-unicode-declared. На этих клетках старая реализация даёт frozen context drift, не новую адресную причину.
- `python3 -B fixtures/workshop_project/perepis_ustojchivost_250/context.py` rc0, FROZEN 223 SOURCES 135 INTERSECTIONS 328 MISSING 0 EXTRA 0.

## Собственное воспроизведение и мутации

Команда `python3 -B "$PWD/tmp/critic250_attack.py"` в указанном env rc0. Одноразовый отдельный Git-мир: модель из BASE, freeze 018/1 и 235/1 с зоной scripts/check_closed_subject.sh, `--write`, затем frozen 812/1 с `ЗОНА Alex Smith: scripts/check_closed_subject.sh`; после отказа отдельный коммит добавляет верную адресную строку, тег 812/1 указывает на него. Ожидаемые rc: write 0, без строки 1, со строкой 0. Сырой вывод:

```
WRITE 0 'FROZEN_SOURCES=2 INTERSECTIONS=2\n' ''
UNDECLARED 1 '' ['AssertionError: NEW_INTERSECTION_MISSING frozen/contracts/812/1 scripts/check_closed_subject.sh']
DECLARED 0 'FROZEN_SOURCES=2 INTERSECTIONS=2\n' ''
MUTATION skip-spaced-zone author-with-space accepted= False rc= 0 last= []
MUTATION skip-spaced-zone author-with-space-declared accepted= True rc= 0 last= []
MUTATION skip-spaced-declaration author-with-space accepted= True rc= 1 last= ['AssertionError: NEW_INTERSECTION_MISSING frozen/contracts/812/1 scripts/check_closed_subject.sh']
MUTATION skip-spaced-declaration author-with-space-declared accepted= False rc= 1 last= ['AssertionError: NEW_INTERSECTION_MISSING frozen/contracts/812/1 scripts/check_closed_subject.sh']
```

Первая мутация самостоятельно вставляет `if ' ' in role: continue` после forward `for role, path, _ in zone_rows(text)`; вторая заменяет `assert re.search(pattern, text, re.M)` на `assert ' ' not in role and re.search(pattern, text, re.M)`. Каждая выполнена через `probe.cell` для author-with-space и author-with-space-declared; первая поймана на отрицательном входе, вторая — на честном соседе. Авторский `--stabs` дополнительно подтвердил адресный author-token-only и честного соседа.

СОВЕТ contracts/250-perepis-ustojchivost.md:39 — rename/symlink путей зон, annotated tags и версии 9/10 самостоятельно в этом повторе не атакованы; отдать reviewer как остаточный поиск. Четырёхзначный `1000` вне действующей грамматики реестра, как установлено вызовом 1; допустимость его здесь не утверждается. Подмена снимка полномочным писателем исключена границей угроз. Будущий production и post-implementation CI не проверены.

## Карта классов

К-01: чисто — сдаточный лист `--run` rc0, дельта=1.
К-02: чисто — вход: неизменённая поверхность, вердикт Crit250a e28a44e46 и diff 56e33d820..e982b0451.
К-03: чисто — вход: неизменённая поверхность, вердикт Crit250a e28a44e46 и diff 56e33d820..e982b0451.
К-04: чисто — contract:64–70, дельта зон не меняет.
К-05: чисто — contract:49–61, команды расширенных клеток.
К-06: чисто — вход: неизменённая поверхность, вердикт Crit250a e28a44e46 и diff 56e33d820..e982b0451.
К-07: чисто — реальные Git-миры и модель; результаты выше.
К-08: чисто — авторский `--stabs` и собственные мутации выше.
К-09: чисто — предыдущий пропуск и сосед воспроизведены выше.
К-10: чисто — probe.py:135–142 проверяет адресную причину и неизменность.
К-11: чисто — вход: неизменённая поверхность, вердикт Crit250a e28a44e46 и diff 56e33d820..e982b0451.
К-12: чисто — build.py:15–23 и :99–115, разбор census и forward общий.
К-13: н/п — вход предыдущего суда: предмет не содержит этого класса.
К-14: чисто — сосед с тем же автором и адресной строкой выше.
К-15: чисто — каталог, модель, production и census выше.
К-16: чисто — вход: неизменённая поверхность, вердикт Crit250a e28a44e46 и diff 56e33d820..e982b0451.
К-17: н/п — вход предыдущего суда: предмет не содержит этого класса.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit250b` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit250b	e982b045109e56ea5816f719900a3c3115fbdbdf
critic	openai-codex/gpt-6.1-terra	allowed	Crit250b	e982b045109e56ea5816f719900a3c3115fbdbdf
```

## Чего недостаёт для freeze

Слово владельца на адресную замену frozen 235 и перенос зоны четырёх файлов implementer (forks/250-snimok-forward.md; ответ пока не получен), строка плана 250. После freeze предусмотрены production, миграция и CI, они не заявлены выполненными.
