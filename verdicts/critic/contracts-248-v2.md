accept
OBJECT=9f149baf4222372f5a7c54651a4b56bf8a118ad7
СУД: repo=dev-harness; предмет=248; фаза=контракт v2; роль=critic; вызов=1 (узкий, v2); сессия=Crit248a-2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=9f149baf4222372f5a7c54651a4b56bf8a118ad7; предыдущий=нет

Узкая область R-0883: две строки контракта и изменение листа сдачи после ленда; v1 ранее принят (`verdicts/critic/contracts-248-v1.md`). Автор обоих коммитов architect, не судья. `git show ff8f83f88` rc 0: только две добавленные строки `contracts/248-done-perenos-obekta-sudej.md:59-60`; тело коммита содержит без отступа ровно предъявленную строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ. `git show 9f149baf4` rc 0: только SDACHA, ProductionBefore заменён ProductionAfter, старый core явно назван историческим. `git diff --stat origin/main...HEAD` rc 0: только эти два файла. Обе удалённые ветки указывают на OBJECT. `cat scripts/consumers.d/*.tsv | wc -l` rc 0: 6. Формы строк и порядок соответствуют `scripts/check_consumers.sh:406-455`, проверена фактическая дверь. `contracts/248-done-perenos-obekta-sudej.md:64` сохраняет зону architect для обоих файлов.

СОВЕТ contracts/248-done-perenos-obekta-sudej.md:55 — `fixtures/workshop_project/done_perenos_248/SDACHA.md:5` называет core текущей последовательной проверкой production rc 0, но `fixtures/workshop_project/done_perenos_248/verify.py:23` сохраняет для `core` ожидание production rc 1. Исторический evidence не переписан; при новом запуске core после зелёной реализации его ожидание не соответствует текущему. Ловец — architect: разделить исторический способ записи и текущий; это не сдаточная дверь и не нарушение двухстрочного изменения контракта.

В изолированной среде `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 GIT_CEILING_DIRECTORIES="$PWD/tmp" VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` последовательно:
- `timeout 60s bash scripts/check_spec_ready.sh . contracts/248-done-perenos-obekta-sudej.md` rc 0, `OK`.
- `bash scripts/check_consumers.sh . contracts/248-done-perenos-obekta-sudej.md` rc 0.
- `bash scripts/check_provodka.sh --grammar . contracts/248-done-perenos-obekta-sudej.md` rc 0.
- `python3 -B fixtures/workshop_project/done_perenos_248/context.py` rc 0: `FROZEN 223 SOURCES 135 INTERSECTIONS 331 MISSING 0 EXTRA 0`. `context.py:68-103` хэширует закреплённые чужие снимки, из своего контракта извлекает зоны и пересечения, а не хэш всего текста; `source.json` содержит хэши носителей, не полный контракт. Поиск `248-done-perenos|contracts/248|sha256` в `config/done_object_transfer*` совпадений не дал.
- `bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --stabs` rc 0: `STABS 17 LINKS 20 ZHIVYH 0`; все контрольные клетки GREEN, адресные мутации RED, честные соседи GREEN.
- `bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --model` rc 0: `CELLS 43 FAILURES 0 RED_CELLS`.
- `bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --repo .` rc 0: `CELLS 43 FAILURES 0 RED_CELLS`.
- `bash scripts/check_sdacha.sh . contracts/248-done-perenos-obekta-sudej.md --run` rc 0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`.

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 9f149baf4222372f5a7c54651a4b56bf8a118ad7 --subject 248 --role critic` rc 0. `git fetch` тега rc 1 `would clobber`: локальная lightweight-ссылка и опубликованный annotated tag имеют разные tag-object, но `git ls-remote` и `git rev-parse` rc 0 показали одинаковый peeled commit `fcd1e192d981be1642ae8894c0850cc29cbf17ff`.

Модельный след `bash scripts/models_actual.sh --tsv --bind --session Crit248a-2` rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit248a-2	9f149baf4222372f5a7c54651a4b56bf8a118ad7
critic	openai-codex/gpt-6.1-terra	allowed	Crit248a-2	9f149baf4222372f5a7c54651a4b56bf8a118ad7
```
В записи HANDOFF указан `Crit248a`, однако след с таким именем относится к старому OBJECT 259069…, а фактическая текущая сессия — `Crit248a-2` на OBJECT этого суда. До материализации оркестратор обязан дополнить запись фактической сессией и моделью и сверить независимость; этот вердикт не подменяет запись.

## Карта классов
К-01: чисто — сдаточный лист rc 0; вход diff двух коммитов.
К-02: чисто — вход заданное слово R-0883 и тело ff8f83f88.
К-03: чисто — вход diff контракта только две строки; frozen 248/1 сохранён.
К-04: чисто — вход зоны строки 64–67, context.py rc 0.
К-05: чисто — вход исходные критерии не изменились, новая потребительская команда rc 0.
К-06: чисто — вход diff: без изменений с v1, изменения обработки отказов среды нет; verdicts/critic/contracts-248-v1.md.
К-07: чисто — check_consumers и --repo . rc 0 на OBJECT.
К-08: чисто — вход diff: без изменений с v1, инварианты и предметные операции не изменены; --stabs rc 0; verdicts/critic/contracts-248-v1.md.
К-09: чисто — вход diff: без изменений с v1, входная грамматика не изменена; verdicts/critic/contracts-248-v1.md.
К-10: чисто — вход diff: без изменений с v1, наблюдаемые эффекты не изменены; verdicts/critic/contracts-248-v1.md.
К-11: чисто — вход diff: без изменений с v1, оракул не изменён; verdicts/critic/contracts-248-v1.md.
К-12: чисто — вход diff: без изменений с v1, формат и валидатор не изменены; verdicts/critic/contracts-248-v1.md.
К-13: н/п — дельта не вводит секретные входы.
К-14: чисто — вход diff: без изменений с v1, новые запреты не добавлены; verdicts/critic/contracts-248-v1.md.
К-15: чисто — census consumers 6 и context 331, команды выше.
К-16: чисто — вход diff: без изменений с v1, класс риска и граница угроз не изменены; verdicts/critic/contracts-248-v1.md.
К-17: н/п — дельта не относится к продуктовой модели 188.

Непроверенное: полный повтор суда реализации v1 и повтор предыдущих атак не входят в узкую область; живой `done_contract.sh` не запускался (операция изменяет состояние). Перед freeze: дополнить и сверить фактическую запись СУД в HANDOFF; затем применить обычную процедуру freeze на этом OBJECT.
