FAIL
OBJECT=9ccb0e68ac60e4fec081391ea60b9c1e04f70370
СУД: repo=dev-harness; предмет=229; фаза=контракт v3; роль=critic; вызов=1/2; сессия=Crit229a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=9ccb0e68ac60e4fec081391ea60b9c1e04f70370; предыдущий=нет; исключение=R-0780/V-0339

## Блок

БЛОКИРУЕТ contracts/229-g1-g9-judges-policy.md:126 — неполная карта пересечений frozen-зон; ошибочный census не замечает как одинаковые имена ролей, так и вложенные в заявленную директорию файлы и роли с дефисом.

ОБЯЗАТЕЛЬСТВО: задание прямо требует для каждого пути зоны пересечения с другими frozen-контрактами, с проверкой живых frozen-блобов; исполнитель должен видеть, какие чужие обязательства сохранять. Метод census 235 сравнивает зоны симметрично независимо от имени роли и исключает лишь общие append-only каталоги вердиктов.

СОСТОЯНИЕ: в frozen/contracts/245/1^{commit}:contracts/245-odin-klass-dyry-sessii.md зона implementer-glm включает fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh и fixtures/workshop_project/odin_agent_140/process_ekrany_140.py. Оба файла лежат внутри зоны implementer 229 fixtures/workshop_project/odin_agent_140/; строки ПЕРЕСЕЧЕНИЕ с 245 нет. В frozen/contracts/235/2^{commit}:contracts/235-zakryt-spawn.md те же роли включают scripts/zamok_predmeta.sh, scripts/make_task.sh, scripts/pre_judge.sh и три CI-пути; соответствующих строк 235 в 229 нет.

НАБЛЮДЕНИЕ: собственный context.py печатает FROZEN 223 BLOBS 222 OVERLAPS 150 MISSING 0, rc 0; он использует `role != author`, проверяет вложенность только в одном направлении и `\w+` не читает имя implementer-glm. Сверка по симметричному правилу 235 с чтением всех последних frozen-блобов дала OVERLAPS 549 MISSING 383. Это не доказательство нарушения поведения ODIN_KLASS: блок состоит в незаявленных пересечениях, а не в требовании менять код 245.

КЛАСС: К-04. СВОЙСТВО ЗАКРЫТИЯ: полный census должен обнаруживать точные совпадения, оба направления вложенности и имена существующих ролей, независимо от совпадения имени исполнителя, и предъявлять все применимые пересечения с сохранением чужих обязательств. Общие каналы вердиктов исключены, как у 235.

Полный список отсутствующих пар (номера через запятую, у каждого — перечисленный путь). Это механическая сверка, не утверждение, что все указанные обязательства семантически конфликтуют:

- architect fixtures/workshop_project/judges_policy_229/: 105.
- implementer .omp/agents/adversary.md: 166,188,192,206,222.
- implementer .omp/agents/architect.md: 166,188,192,222,237.
- implementer .omp/agents/critic.md: 166,188,192,206,222,237.
- implementer .omp/agents/orchestrator.md: 037,124,166,167,169,171,172,186,188,192,199,222,237,998.
- implementer .omp/agents/reviewer.md: 166,188,192,206,222.
- implementer config/judges-policy.json: 002,003.
- implementer fixtures/parsing_hygiene_battery/profiles/zamok_predmeta.sh: 140,208.
- implementer fixtures/workshop_project/odin_agent_140/: 054,055,167,234,245.
- implementer harness.project.json: 095,097,162,234,243,996.
- implementer roles/adversary.md: 166,188,192,206.
- implementer roles/architect.md: 012,188,192,237.
- implementer roles/critic.md: 166,188,192,206,237.
- implementer roles/orchestrator.md: 012,072,074,094,095,099,104,124,166,167,169,171,172,182,186,188,192,199,237,998.
- implementer roles/reviewer.md: 166,188,192,206.
- implementer scripts/freeze_contract.sh: 013,027,036,038,043,060,078,084,122,187,193,226,992,996.
- implementer scripts/make_task.sh: 095,103,136,161,166,168,169,170,184,187,203,226,234,235,996.
- implementer scripts/pre_judge.sh: 071,171,185,232,235.
- implementer scripts/profile_resolver.sh: 054,055,057,059,094,095,097,112,171,184,226,234,243,992,996.
- implementer scripts/zamok_predmeta.sh: 171,180,199,233,234,235,239.
- orchestrator .github/workflows/ci.yml: 140,141,142,145,146,147,148,149,153,154,157,158,159,163,166,167,168,169,170,171,172,173,174,175,177,178,181,182,184,185,186,187,188,189,190,191,192,193,195,196,197,198,199,200,201,203,204,205,206,207,208,209,210,211,212,217,218,219,221,222,223,224,226,227,228,231,232,233,234,235,236,238,239,241,242,243,245,994,995,997,998.
- orchestrator registry/ci-steps.tsv: 140,141,142,143,145,146,147,148,149,153,154,157,158,159,163,166,167,168,169,170,171,172,173,174,175,177,178,181,182,184,185,186,187,188,189,190,191,192,193,195,196,197,198,199,200,201,203,204,205,206,207,208,209,210,211,212,217,218,219,221,222,223,224,226,227,228,231,232,233,234,235,236,238,239,241,242,243,245,995.
- orchestrator registry/ci-zamery.tsv: 140,141,142,143,145,146,147,148,149,153,154,157,158,159,163,166,167,168,169,170,171,172,173,174,175,177,178,181,182,184,185,186,187,188,189,190,191,192,193,195,196,197,198,199,200,201,203,204,205,206,207,208,209,210,211,212,217,218,219,221,222,223,224,226,227,228,231,232,233,234,235,236,238,239,241,242,243,245,995.

## Остатки и граница суда

СОВЕТ contracts/229-g1-g9-judges-policy.md:93 — `grant-future-refs` сравнивает accounting до/после тегов, но настоящая дверь `--sudit` вызывается только после добавления тегов; сравнение эффекта самой двери до и после в двух одинаковых мирах не предъявлено. Ловец reviewer; замечание к тесту при честной модели не повышаю до FAIL.

СОВЕТ contracts/229-g1-g9-judges-policy.md:93 — собственная мутация удаления `row != expected` оставляет выбранную клетку grant-malformed зелёной, потому что она использует иной заведомо неверный ownerDecision; это не доказывает зелёный полный прогон и не доказывает дефект production. Ловец architect/reviewer.

История: `git diff frozen/contracts/229/2^{commit} HEAD -- contracts/229-g1-g9-judges-policy.md` rc 0: 25 добавленных строк, удалений нет. Merge-сообщение содержит РАЗРЕШИЛ-ВЛАДЕЛЕЦ на технический адресный допуск без смены истории и общего лимита. Арбитраж 090 прочитан, он не сам даёт допуск. Прямой первоисточник V-0339 в доступных registry/docs поиском не найден; его не выдаю за прочитанный. HANDOFF по заданному адресу отсутствует, поэтому запись счёта там не подтверждена; это не подменяется выводом models_actual.

`check_zones.sh` читает зоны из frozen-блобов (предстоящий v+1 — только при предусмотренной конъюнкции accept и owner); `check_contract_frozen.sh` сопоставляет блобы plans/ и contracts/ HEAD с тегами, а не проверяет полноту пересечений. Ошибочный вызов `bash scripts/check_zones.sh contracts/229-g1-g9-judges-policy.md` вернул rc 1, поскольку первый аргумент должен быть корнем; результата проверки зон он не доказывает. `bash scripts/check_precision_gate.sh . contracts/229-g1-g9-judges-policy.md` rc 0, OK, также не заменяет живой census.

След модели целиком, `bash scripts/models_actual.sh --tsv --bind --session Crit229a`, rc 0:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit229a	9ccb0e68ac60e4fec081391ea60b9c1e04f70370
critic	openai-codex/gpt-6.1-terra	allowed	Crit229a	9ccb0e68ac60e4fec081391ea60b9c1e04f70370
```
config/agent_models.json: critic → apex-sol → gpt-terra, autoFallback false. setup rc 0, HEAD и origin/wip/229/obj-v3 совпали.

Сдаточный лист: `env -i PATH="$PATH" HOME=/tmp/dev-harness-verify/Crit229a/tmp TMPDIR=/tmp/dev-harness-verify/Crit229a/tmp LANG=C.UTF-8 SDACHA_TIMEOUT_SEK=1700 SDACHA_BUDZHET_SEK=4800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/229-g1-g9-judges-policy.md --run` завершился зелёным: `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=2)`, 1894.98 с; последняя операция скрипта после этой строки — exit 0. Он включает --stabs; отдельный вывод листовых команд скрипт не сохраняет.

Автор изменения 86c073ffd — architect; `bash scripts/models_actual.sh --tsv --bind --session Architect229f` rc 0 вернул два одинаковых `architect openai-codex/gpt-6.1-sol allowed Architect229f -`; это не сессия критика.

## Атаки

Одноразовый git clone под собственной копией. Замена в model/scripts/judges_policy.py `if row != expected:` на `if False:`; первоначальный вызов `--model --case grant-malformed` вернул rc 2 `NOT_IMPLEMENTED: CARRIER_CHANGED model/scripts/judges_policy.py`, не предметная краснота. Честный исходный runner с `--repo <одноразовый-клон>/fixtures/workshop_project/judges_policy_229/model --case grant-malformed` вернул rc 0:
```
KLETKI 156 STABY 51 SVJAZI 71
grant-malformed ok
KLETKI 1 KRASNYH 0
```

Смежный механизм: в одноразовой модели удалено `.kind != "tekhnicheskij-dopusk"` из существующей операции `sankcija_ucheta`; `W --repo <одноразовый-клон>/fixtures/workshop_project/judges_policy_229/model --case grant-content-repeat` rc 1:
```
KLETKI 156 STABY 51 SVJAZI 71
grant-content-repeat KRASNO RC 0!=1 'PUSCHEM Extra229 dev-harness/141 (sudja/critic)\n' ''
KLETKI 1 KRASNYH 1
```
`env -i ... W --model --case grant-future-refs` rc 0:
```
KLETKI 156 STABY 51 SVJAZI 71
GRANT229 grant-future-refs one START; second refused; history unchanged
grant-future-refs ok
KLETKI 1 KRASNYH 0
```

## Карта классов

К-01: чисто — setup rc 0; precision rc 0; сдаточный лист rc 0.
К-02: чисто — merge-сообщение разрешения и diff v2..OBJECT; прямой текст слова V-0339 не найден.
К-03: чисто — frozen 235/245 и К-04 выше; семантическая замена ODIN_KLASS не установлена.
К-04: блок — неполный census и 383 пары выше.
К-05: чисто — команды раздела приёмки и rc в контракте.
К-06: чисто — код runner и реальный rc 2 CARRIER_CHANGED выше.
К-07: чисто — настоящий Git/world в grant_cells.py, setup rc 0.
К-08: чисто — две собственные мутации выше; ограничение отдельной клетки является остатком.
К-09: чисто — grant_cells.py: адреса, две технические причины и stop; полный перечень не заморожен.
К-10: чисто — grant_cells.py проверяет адрес, START, префикс журнала и отсутствие повторного START.
К-11: чисто — фактический future-refs прогон и ограничение сравнения эффекта выше.
К-12: чисто — canonical json.dumps и Git plumbing в model/scripts/judges_policy.py.
К-13: н/п — секретные входы не предмет канала; подлинность через опубликованный origin/main.
К-14: чисто — grant-future-refs rc 0 и preflight до START в grant_cells.py.
К-15: чисто — каталог из фактической выбранной клетки: 156/51/71; полный список 383 пар выше.
К-16: чисто — КЛАСС РИСКА и обе стороны модели угроз в контракте; ложь издателя и компрометация origin названы остатком.
К-17: н/п — станционные двери, продуктовая модель не меняется.
