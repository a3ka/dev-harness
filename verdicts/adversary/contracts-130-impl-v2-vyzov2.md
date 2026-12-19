accept
OBJECT=b4b5d0ecea53823dd8580315c21d45f850b07d73
СУД: repo=dev-harness; предмет=130; фаза=реализация v2; роль=adversary; вызов=2; сессия=Adversary130v2c; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=b4b5d0ecea53823dd8580315c21d45f850b07d73; предыдущий=708882089cb4f5b7d1fa9600ea52f8a558c696b7

## Повтор блока вызова 1 и имена

На неизменённом OBJECT локальный bare-origin, main с `contracts/130-main.md`, `contracts/130-evil\n.md` и `verdicts/critic/contracts-130-v1.md` (`accept`); тег над тем же коммитом. `GIT_EXCHANGE_GUARD_CANONICAL=<bare> bash <OBJECT>/scripts/gitw push origin refs/tags/frozen/contracts/130/1`:
```
rc=1
gitw ТЕГ-ОТКАЗ: frozen/contracts/130/1: текст не в main цели: под тегом файлов contracts/130-*.md: 2 (нужен ровно один)
 git --git-dir <bare> show-ref --verify refs/tags/frozen/contracts/130/1: rc=128 (тега нет)
```
Класс прошлого блока закрыт на этом входе. Дополнительно 120 изолированных миров: корень и `.harness/`, имена с LF, CR, TAB, кавычкой, обратной косой, пробелом, дефисом после `130-`, кириллицей, `é`, emoji, NFD `e\u0301`, NFC, 230-символьным компонентом, `$`/backtick/`*`/`?`/`[`, `130-v2-draft\u200b.md`. Для каждого в каждой раскладке отдельно: два файла → rc 1 n=2 и тега нет; один файл → rc 0 и тег есть; изменённый blob → rc 1 и тега нет; FAIL вместо accept → rc 1 и тега нет. 120/120 сошлись. Например сырой вывод:
```
('', 'evil\n', 'two') rc 1 target 128 OK 'gitw ТЕГ-ОТКАЗ: frozen/contracts/130/1: текст не в main цели: под тегом файлов contracts/130-*.md: 2 (нужен ровно один)'
('', 'evil\n', 'one') rc 0 target 0 OK '... [new tag] frozen/contracts/130/1 -> frozen/contracts/130/1'
('.harness/', 'v2-draft\u200b', 'two') rc 1 target 128 OK 'gitw ТЕГ-ОТКАЗ: frozen/contracts/130/1: текст не в main цели: под тегом файлов contracts/130-*.md: 2 (нужен ровно один)'
NUL test: ValueError embedded null byte
```
Скрипт строил отдельный клиент и bare-цель в одноразовых каталогах своей копии, добавлял/коммитил файлы, пушил main обычным git до установки тега и вызывал реальный gitw OBJECT; результат цели читал отдельным `show-ref`. Тест NUL — системный вызов создания имени, не конструирование Git tree. Отдельно `git --version`: 2.43.0; bash 5.2.21.

## Независимые мутации production

Одноразовый `git clone --shared` OBJECT внутри своей копии; каждая замена — из исходного файла, не накопительно. `B=bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh`; вызов `B --repo <clone> --seed 7 --cell <клетка>`. Это адресные прогоны, не утверждение о полной батарее для каждой мутации. Выходы ниже — исходные строки различия и итог (пути одноразовых bare-целей опущены).

| Подмена | Клетка | rc и сырой существенный вывод |
|---|---|---|
| `ls-tree --name-only` вместо `-z`, чтение строк | c68-dva-lf | 1: `publish rc=0, ожидался 1`; `клеток 1, сошлось 0, расхождений 1` |
| `mapfile -t` вместо `mapfile -d '' -t`, `ls-tree -z` сохранён | c68-dva-lf | 1: `нет точной причины отказа: ... под тегом файлов contracts/244-*.md: 2 (нужен ровно один)`; 0/1 |
| исходная форма только ASCII | c71-dva-kirillica | 1: `publish rc=0, ожидался 1`; 0/1 |
| пропускать пути с LF как вне раскладки | c68-dva-lf | 1: `publish rc=0, ожидался 1`; 0/1 |
| blob читать по `printf %q` от пути | c82-odin-lf-staryj-blob | 1: `publish rc=0, ожидался 1`; 0/1 |
| исключать draft до снятия проектного префикса | c61-proekt-kontrakt-i-draft | 1: `publish rc=1, ожидался 0; stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/244/1: текст не в main цели: под тегом файлов contracts/244-*.md: 2 (нужен ровно один)`; 0/1 |
| удалить числовую проверку k≥2 | c57-draft-v1 | 1: `publish rc=0, ожидался 1`; 0/1 |
| исключить любой `NNN-*-draft.md` | c54-draft-bez-versii | 1: `publish rc=0, ожидался 1`; 0/1 |
| убрать якоря только у draft-regex | c55-draftx | 0: `КЛЕТКА c55-draftx: СОШЛОСЬ`; 1/1 |
| blob по `printf %q`, на честном положительном соседе | c79-odin-lf | 0: `КЛЕТКА c79-odin-lf: СОШЛОСЬ`; 1/1, но тот же стаб пойман c82 выше |

Без якорей draft-regex это не доказанный обход: второй, неизменённый якорный фильтр множества не пропускает пути с лишним префиксом или суффиксом; проверка c55 отдельно подтверждает лишь этот пример. Синтаксически ошибочная первоначальная подмена «вне раскладки» дала `hold rc=2`; в поимку не засчитывается, заменена рабочей LF-подменой. Проверка 127 в process substitution: `set -euo pipefail; mapfile -d '' -t a < <(printf ''; exit 127)` → `producer127_mapfile_rc=0 count=0`; не доказано достижимое нарушение на честном OBJECT. Пустой поток даёт `empty=0`, `printf 'one\0two\0'` → `trailing=2 one=one two=two`. Гард не включает `set -e`; массив наполняется в текущем shell, а не в подоболочке. Сама потеря кода производителя — совет для отдельного анализа fail-closed, не доказательство допуска.

## Область и остатки

`git diff 708882089 b4b5d0ece --name-status`: пять файлов только в `fixtures/workshop_project/teg_posle_teksta_130/` и `scripts/gitw_teg_130.sh`, выходов из зон нет. `scripts/gitw` не менялся. Production diff: scalar → NUL-массив, fallback и цикл по полным именам; остальная логика не менялась. Сравнение клеток и `podmena.py`: c01–c67 не удалены; прежние s1–s48 сохранены, якоря s47/s48 адаптированы к модели; добавлены c68–c83 и s52–s59. В `gitw`/соседнем гарде других построчных читателей путей контракта не найдено: строки пробы состава — porcelain refspec, строковый `git remote` — имена remote, не дерево контракта. grep по `ls-tree|name-only|ls-files|mapfile|read -|for ... $(...)` выполнен по обоим файлам.

Shellcheck 0.11.0: rc 1, прежний `SC2034` (`rc appears unused`, строка 168), не новая находка.

ОСТАТОК: сквозные done/ленд и иные читатели NNN-*.md вне гарда; К-03; консультант (R-4 контракта).
В контракте нет строк НЕ ЗАЩИЩАЕТ с ловцом adversary; атаковать отдельные такие строки не требовалось. `judges.policy.testFinding=residual`.

НЕ ПРОВЕРЕНО: живой сетевой push; поведение частичного/упавшего `ls-tree` в настоящем gitw; входы с произвольными невалидными UTF-8 байтами и типами Git tree; полные батареи на каждой отдельной мутации.

## Регресс и позитивный контроль

Перед тяжёлой батареей `sleep 120`: load1 19.26, диск 84%. `bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --batteries` rc 0; ниже дословные итоговые строки включённых команд:
```
CELLS 83
STABS 56
ИТОГ 130 (модель): клеток 83, сошлось 83, расхождений 0 (seed 7, NNN 244, v 1)
ИТОГ 130 (стабы): стабов 56, поймано 56, непойманных 0 (seed 7)
ИТОГ 130 (модель): клеток 83, сошлось 83, расхождений 0 (seed 42, NNN 272, v 1)
ИТОГ 130 (стабы): стабов 56, поймано 56, непойманных 0 (seed 42)
ИТОГ 130 (продукт): клеток 48, сошлось 48, расхождений 0 (seed 7, NNN 244, v 1)
ИТОГ 130 (стабы): стабов 29, поймано 29, непойманных 0 (seed 7)
ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 7, NNN 244, v 1)
NOT_IMPLEMENTED: нет такой клетки: net-takoj
RC 2 EXPECTED 2
CHECK_V2 mismatches 0
```
Отдельно `B --repo . --seed 42` rc 0:
```
ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 42, NNN 272, v 1)
```
`env PATH=/nonexistent /bin/bash <absolute-B> --repo . --seed 7` rc 2, а не успех:
```
... red_teg_posle_teksta_130.sh: line 27: dirname: command not found
NOT_IMPLEMENTED: нет git в PATH
```
Стабы s01 (всегда допуск) и s02 (всегда отказ) пойманы соответственно c02 и c01; c51 ловит ложный допуск пустого результата. Эти прогоны — позитивный контроль работающей проверки, не доказательство отсутствия всех дефектов.

`bash fixtures/gitw/red_gitw_obmen.sh` rc 0 (перед запуском load1 19.09, диск 84%):
```
gitw: батарея зелёная (клетки г0-г28б + 38 стабов на своих клетках)
RESULT exchange rc=0
```

`bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --syntax` rc 0:
```
COMMAND bash scripts/validate_std.sh bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh
RC 0 EXPECTED 0
COMMAND bash scripts/validate_std.sh bash fixtures/workshop_project/teg_posle_teksta_130/model/gitw_teg_130.sh
RC 0 EXPECTED 0
COMMAND bash scripts/validate_std.sh bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh
RC 0 EXPECTED 0
CHECK_V2 mismatches 0
```

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary130v2c` rc 0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary130v2c	b4b5d0ecea53823dd8580315c21d45f850b07d73
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary130v2c	b4b5d0ecea53823dd8580315c21d45f850b07d73
```
