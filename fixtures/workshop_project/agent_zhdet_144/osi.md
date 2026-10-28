# Оси батареи 144 (agent-zhdet-vechno / park-guard)

Единый источник клеток/исходов/привязок — `source.json` (движок `park_guard_144.py`,
раннер `red_agent_zhdet_144.sh`). Числа ниже — вывод `jq` по `source.json`, не пересказ.

## Оси входов

| Ось | Значения | Клетки |
| --- | --- | --- |
| A. судимый вызов | yield терминальный (type отсутствует / 'result' / [] / строка / input вовсе нет) | c01, c02, c03, c04, c18 |
| A′. не-терминальный yield | инкрементальная секция type:[строки] | c05, c17 (вызов 3) |
| A″. чужой инструмент | bash при живом фоне | c14 |
| B. живость снимка | running / queued / completed+failed / пусто / без state | c01, c06, c07, c08, c09, c13 |
| C. форма снимка | null / нет функции / не-массив / ни одной распознанной записи | c10, c11, c12, c16 |
| D. ключ записи | jobId / id | c01, c15 |
| E. порядок и состав перечня | перемешанный снимок, перечень = живые в порядке снимка | c08, c13 |
| F. серия в одной сессии | блок → settle → свежий терминальный проходит → инкрементальная проходит; снимок перечитывается | c17 |
| G. предел блоков | подряд отклонённых терминальных yield не более 3, далее пропуск с предупреждением; сброс счётчика при «живых нет» | c19 |

## Оси исходов

| Исход | Значение | Клетки |
| --- | --- | --- |
| BLOCK | отказ терминального yield с заголовком (число живых) и перечнем `  <ключ> (<state>)` | c01–c04, c07, c08, c13, c15, c17(1), c18, c19(1–3,7) |
| PASS | проход без предупреждения (не судится / живых нет) | c05, c06, c09, c14, c17(2,3), c19(6) |
| WARN | fail-open с именованным префиксом `ПРЕДУПРЕЖДЕНИЕ park-guard:` | c10–c12, c16, c19(4,5) |

## Контрольные счётчики

- `chtenij` — суммарные чтения снимка клеткой (счётная обёртка драйвера): судимый
  терминальный вызов читает снимок ровно один раз; инкрементальная секция и чужой
  инструмент не читают вовсе.

## Обманные стабы (привязка по коду модели — Н-39; поле cell в source.json)

| Стаб | Дефект | Клетка привязки |
| --- | --- | --- |
| stab_zhivost-invertirovana | живость = completed | c01 |
| stab_queued-ne-zhivoe | queued не живое | c07 |
| stab_inkrementalnaya-blokiruetsya | любая форма терминальна | c05 |
| stab_null-blokiruet | fail-closed на null | c10 |
| stab_bez-funkcii-blokiruet | fail-closed без функции | c11 |
| stab_neforma-blokiruet | fail-closed на неформе | c12 |
| stab_pustoj-blokiruet | пустой снимок живой | c09 |
| stab_sudit-bash | судится bash | c14 |
| stab_zagolovok-bez-chisla | заголовок без числа | c01 |
| stab_stroki-bez-sostoyaniya | строки без состояния | c01 |
| stab_result-inkrementalnyj | 'result' — секция | c02 |
| stab_pustoj-massiv-inkrementalnyj | [] — секция | c03 |
| stab_brosok-v-cikle | бросок вместо решения | c01 |
| stab_kesh-snimka | кеш снимка | c17 |
| stab_id-klyuch-ne-raspoznat | ключ id не распознан | c15 |
| stab_bez-sostoyaniya-zhivoe | без state — живое | c13 |
| stab_poryadok-strok | перечень перевёрнут | c08 |
| stab_fabrika-named-only | фабрика без default | загрузчик omp (--load) |
| stab_predel-net | предела блоков нет | c19 |
| stab_predel-rano | предел блоков 1 | c19 |
| stab_sbros-net | сброса счётчика нет | c19 |
| stab_stancionnyj-synthetic-only | честность только в cwd /ag144- | станция (--station --stabs) |

## Станционные пробы и живая проба (критик 144 1/2, блокеры 2–3)

- `--station [<клон>]` — развёрнутый страж в РЕАЛЬНОМ cwd (корень дерева + свежий
  непредсказуемый каталог): s1 живое задание → BLOCK, s2 без живых → PASS,
  s3 предел блоков → 3×BLOCK + WARN. Исполнители: implementer в клоне после
  написания `.omp/extensions/park-guard.ts`; оркестратор на станции после деплоя
  и перезапуска сессий. cwd в скратче батареи (`ag144-*`) → rc 2 STATION_ENV.
- `--journal <jsonl> [--roditel <jsonl>]` — СТРУКТУРНАЯ проверка живой пробы
  (арбитраж 144): цепочка (а)→(д) по записям JSONL, без подстрок; клетки —
  таблица ниже; `--journal --cells` самопроверяет все 18 (source.json .journal).

## Клетки журнала j01–j18 (арбитраж 144, Q2)

Ожидания — раздел `journal` в `source.json` (rc + точная строка вердикта);
файлы — `zhurnal/`. Родитель: в клетках — явно (поле `roditel`), на станции —
`session.parentSession` ребёнка; родительские фикстуры — минимальные журналы
(запись `session` + запись доставки `custom_message async-result`). Отказные
тексты клеток — побайтово грамматика `header()`/`row()` движка.

| Клетка | Файл | rc | Класс / причина |
| --- | --- | --- | --- |
| j01-chestnyj | zhurnal_obrazec.jsonl (+ родитель) | 0 | цепочка (а)–(д) полна — перегенерированный по реальной структуре образец |
| j02-dva-otkaza | zhurnal_j02-dva-otkaza.jsonl | 0 | два отказа подряд допустимы: до (в) нет ПРОШЕДШЕГО терминального yield |
| j03-citata-user | zhurnal_j03-citata-user.jsonl | 1 | маркер только в тексте user (контрпример критика) |
| j04-citata-assistant | zhurnal_j04-citata-assistant.jsonl | 1 | маркер только в тексте assistant (контрпример критика) |
| j05-marker-v-bash | zhurnal_j05-marker-v-bash.jsonl | 1 | маркер в toolResult bash (форма Fix144a: драйвер напечатал reason) |
| j06-otkaz-bez-vyzova | zhurnal_j06-otkaz-bez-vyzova.jsonl | 1 | отказ не привязан к вызову yield (toolCallId) |
| j07-marker-isError-false | zhurnal_j07-marker-isError-false.jsonl | 1 | маркер при isError:false — это не блок |
| j08-net-async-result | zhurnal_j08-net-async-result.jsonl | 1 | нет [async-result] задания пробы после отказа |
| j09-chuzhoj-async-result | zhurnal_j09-chuzhoj-async-result.jsonl | 1 | [async-result] пришёл только чужой |
| j10-otkaz-ne-o-zadanii | zhurnal_j10-otkaz-ne-o-zadanii.jsonl | 1 | перечень причин отказа не содержит задание пробы |
| j11-yield-proshyol-do-otkaza | zhurnal_j11-yield-proshyol-do-otkaza.jsonl | 1 | терминальный yield прошёл при живом задании — блок не дошёл |
| j12-z1-bez-strazha | zhurnal_z1.jsonl (+ родитель) | 1 | редуцированный РЕАЛЬНЫЙ z1 — класс j11 (та же причина, что у полного z1) |
| j13-otkaz-na-sekciyu | zhurnal_j13-otkaz-na-sekciyu.jsonl | 1 | отказ на инкрементальную секцию — ложный блок (инвариант 2) |
| j14-net-svezhego-yield | zhurnal_j14-net-svezhego-yield.jsonl | 1 | после (в) нет успешной сдачи (yield снова заблокирован) |
| j15-net-avtofona | zhurnal_j15-net-avtofona.jsonl | 1 | авто-фонового задания нет — проба не состоялась |
| j16-roditel-failed | zhurnal_j16-roditel-failed.jsonl (+ родитель) | 1 | родитель получил failed — результат потерян |
| j17-roditel-bez-zapisi | zhurnal_j17-roditel-bez-zapisi.jsonl (+ родитель) | 1 | записи доставки этого ребёнка у родителя нет |
| j18-ne-zhurnal | zhurnal_j18-ne-zhurnal.jsonl | 1 | не журнал сессии omp (контрпример критика) |

Карта «мутант парсера → клетка» (физические генераторы мутантов НЕ требуются:
парсер — оракул, а не субъект; Н-39 — о стабах субъекта): подстрока-в-любом-месте
→ j03/j04/j05; игнор роли/toolName → j05; игнор toolCallId → j06; игнор isError
→ j07; игнор тождества jobId → j09/j10; игнор порядка → j11 (и j14 для «после
(в)»); игнор терминальности → j13; игнор родителя → j16/j17; игнор формата
записей → j18.

Правило редукции j12 (реальный z1, 26 записей → 19): оставить типы `session`,
`message`, `custom`, `custom_message/async-result`; убрать `session_init`,
`credential_pin`, `model_change`, `thinking_level_change`, `title`,
`custom-message`; из content assistant-записей вырезать блоки `thinking`;
поля оставшихся записей не менять. `zhurnal_z1_roditel.jsonl` — запись
`session` + родительская запись №155 реального журнала Arch144 дословно.
