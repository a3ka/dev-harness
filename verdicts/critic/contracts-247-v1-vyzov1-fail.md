FAIL
OBJECT=db3b81eeb90fd8c6c38a7c29121058e36244076c

СУД: repo=dev-harness; предмет=247; фаза=контракт v1; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit247b-2; модель-факт=openai-codex/gpt-6.1-terra; SHA=db3b81eeb90fd8c6c38a7c29121058e36244076c; предыдущий=нет, предыдущие попытки прерваны без вердикта; исключение=нет.

## Блокирующие находки

БЛОКИРУЕТ contracts/247-done-nechislovye-metki-vyzova.md:34 — адресный допуск противоречит действующим frozen-обязательствам; решение о законном переходе оставлено открытым до freeze (:442–445).
ОБЯЗАТЕЛЬСТВО: frozen 224/1 И4 требует CONFLICT без тега при неконформном вызове; frozen 231/1 И4 сохраняет проверку всех полей по этой грамматике. AGENTS.md правила 10–11 не позволяют молча ослаблять frozen-норму.
СОСТОЯНИЕ: носитель adversary impl-3 содержит `вызов=узкий ...`, его полный blob зарегистрирован и call=3; предъявлен именно этот сценарий и хотфикс.
НАБЛЮДЕНИЕ: 247 требует rc 0 и annotated done, а действующие frozen-обязательства требуют CONFLICT. Ссылка на R-0168 из 232 разрешает адресное изменение 193, не устанавливает разрешение на 224/231. Контракт сам называет полномочную строку и v+1 незаполненным решением; решения владельца на изменение этих норм в предъявленном кандидате нет.
КЛАСС: К-03.
СВОЙСТВО ЗАКРЫТИЯ: полномочная роль принимает адресное изменение разрешённого риска и обеспечивает согласованный законный маршрут для всех затронутых frozen-обязательств, включая 224 и 231, прежде чем требовать несовместимого поведения; если полномочия нет — вопрос владельцу. Критик не выдаёт строку владельца.

БЛОКИРУЕТ contracts/247-done-nechislovye-metki-vyzova.md:76 — необходимый остаточный риск раздельной ref-политики отсутствует в контрактном НЕ ЗАЩИЩАЕТ.
ОБЯЗАТЕЛЬСТВО: предъявленное задание требует назвать этот остаток с ловцом; граница угроз должна называть остающийся риск.
СОСТОЯНИЕ: `scripts/done_contract.sh:414–415` берёт формы из HEAD установки, а контракт :44 требует реестр и схему из origin/main установки; эти ref могут расходиться.
НАБЛЮДЕНИЕ: НЕ ЗАЩИЩАЕТ :81–87 этот рассинхрон не называет. SDACHA.md называет лишь кандидата будущей записи об унификации, что не является ловцом в границе контракта.
КЛАСС: К-16.
СВОЙСТВО ЗАКРЫТИЯ: явно назвать свойство остаточного риска и существующего ответственного ловца, не переобъявляя fail-closed как общую согласованность политик.

## Остатки и решения

СОВЕТ contracts/247-done-nechislovye-metki-vyzova.md:49 — батарея при честной модели не различает удаление проверки повторов JSON-ключей. Это тестовый остаток, не дефект честного production; ловец reviewer и очередь architect (judges.policy.testFinding=residual). Вход — прямо запрещённый контрактом повтор JSON-ключа, механизм — удаление существующего в модели блока `PY_247_REGISTRY_KEYS`, а не добавление произвольного фильтра. См. собственную атаку ниже.

СОВЕТ contracts/247-done-nechislovye-metki-vyzova.md:7 — контекст называет 9 записей, хотя :24–26 и хотфикс называют 7 переносимых строк, Б1 содержит 8 blob (один без поля вызова), девятый impl-2 числовой. Сверка `git diff origin/main origin/owner/stable-16-done-call-blobs -- scripts/done_contract.sh config/done_call_blobs.tsv` rc 0: семь записей impl-3…9. Привести контекст к измеренной численности.

СОВЕТ contracts/247-done-nechislovye-metki-vyzova.md:60 — заявлен полный честный контроль перед каждым стабом, но `probe.py:315–323` делает один общий CONTROL перед циклом связей; результаты стабильных стационарных миров от этого не становятся ложными, но счётное описание следует исправить. Ловец reviewer.

Хотфикс: да, явное оформление и миграция необходимы по условию R-0843; они есть в :22–28. На совпадении blob и call=имени предполагаемый 247 сохраняет допуск, но строже хотфикса по опубликованному источнику, валидности всего реестра, дублям и plain-форме; на отсутствии записи сохраняет отказ. Сам перенос живых семи записей и их истинность батареей не доказаны: это названный риск миграции, ловец review PR и прогон done 231. На HEAD нет реализованной миграции, что соответствует порядку после freeze.

До freeze также необходимы строка плана 247 и accept по этому OBJECT; вердикт принимается только после сверки учёта. В доступном на OBJECT HANDOFF записи запуска 247 нет; попытка запросить Main через agent://Main отклонена Н-85, поэтому фактическая запись в текущем state не подтверждена. Требуется дописать/сверить HANDOFF с фактической моделью и независимостью до материализации. Новый контракт сам по себе не требует `РАЗРЕШИЛ-ВЛАДЕЛЕЦ` в коммите 247; это не устраняет необходимость полномочного перехода чужих frozen-норм.

## Проверки и сырые атаки

- `git remote -v` rc 0, origin отсутствовал; `git remote add origin ... && git fetch origin wip/247/critic && git switch -C wip/247/critic db3b81eeb90fd8c6c38a7c29121058e36244076c && git rev-parse origin/wip/247/critic` rc 0, ответ совпал с OBJECT.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object db3b81eeb90fd8c6c38a7c29121058e36244076c --subject 247 --role critic` rc 0.
- `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/247-done-nechislovye-metki-vyzova.md --run` rc 0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=0)`. Лист проверил заявленные rc восьми команд последовательно, включая --model, --stabs, --repo, context и грамматику; не утверждаю, что видел их отдельный сырой вывод в этом прогоне.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/247-done-nechislovye-metki-vyzova.md` rc 0: `OK`.
- `git show frozen/contracts/224/1:contracts/224-svezhest-verdikta-done.md` rc 0; `git diff 2e1ff3547 db3b81eeb --stat` rc 0; источник Б1 прочитан. Census и подключение потребителя входят в сдаточный прогон.
- Самостоятельный `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --stabs` rc 0, сырой итог: CONTROL все 23 GREEN; далее:
```
stabs/no-registry-lookup/done_contract.sh hit-review RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md\n'
stabs/no-registry-lookup/done_contract.sh hit-adversary RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: adversary: verdicts/adversary/contracts-777-impl-3.md\n'
stabs/prefix-match/done_contract.sh prefix-blob-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/case-insensitive/done_contract.sh uppercase-blob-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/worktree-registry/done_contract.sh worktree-registry-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/subject-registry/done_contract.sh subject-registry-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/call-mismatch-allowed/done_contract.sh call-mismatch-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/plain-covered/done_contract.sh plain-marker-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/duplicate-allowed/done_contract.sh duplicate-blob-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
STABY 8 SVJAZI 9 ZHIVYH 0
```
- Собственная атака в одноразовых Git-мирах внутри `tmp/j`: загрузил модель, удалил только блок `python3 ... PY_247_REGISTRY_KEYS`, вызвал `probe.suite(mutant, CASES, 'MUTANT', root)` для 23 клеток. Команда `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B "$PWD/tmp/attack247.py"` rc 0. Сырой вывод: `ATTACK removing duplicate JSON key rejection`; все 23 `MUTANT ... GREEN` (пять положительных RAW_RC 0, 18 отказных RAW_RC 1); `RED 0`.
- Честный сосед и достижимый эффект той же мутации: `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B "$PWD/tmp/attack247-neighbor.py"` rc 0. В опубликованном реестре одно значение version продублировано при неизменной валидной записи hit-review; модель и мутант получают тот же мир. Сырой вывод:
```
honest rc 0 stdout b'' stderr b'' tags 'done/contracts/777/1'
honest-duplicate rc 1 stdout b'' stderr b'done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md\n' tags ''
mutant-duplicate rc 0 stdout b'' stderr b'' tags 'done/contracts/777/1'
```

Не проверены живой done 231, реальный перенос записей, будущая реализация и CI-проводка; pre_critic не повторял по заданию. Синтетическая батарея не проверяет достоверность исторических вызовов.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, precision rc 0.
К-02: чисто — вход задания и Б1; hotfix diff rc 0.
К-03: блок — несовместимые frozen-обязательства 224/231.
К-04: чисто — context входит в check_sdacha rc 0; зоны перечислены.
К-05: чисто — приёмочные команды :54–64 и лист; check_sdacha rc 0.
К-06: чисто — вход: контракт :68 задаёт rc 2 NOT_IMPLEMENTED для отсутствия инструмента.
К-07: чисто — check_sdacha rc 0 включает --model и --repo.
К-08: чисто — --stabs rc 0; обнаруженный тестовый остаток JSON-ключа указан отдельно.
К-09: чисто — вход: каталог CASES probe.py и обе роли в --stabs.
К-10: чисто — вход: probe.py suite проверяет трубы, HEAD и тип/цель тега.
К-11: чисто — вход: ожидания make_world до вызова субъекта.
К-12: чисто — вход: схема и validate_std json в модели.
К-13: н/п — секреты и внешние строки секрета не предмет.
К-14: чисто — честный сосед в собственной атаке rc 0; полный перебор эквивалентов не заявляется.
К-15: чисто — вход: фактический diff хотфикса и --stabs; две неточности в советах.
К-16: блок — неназванный остаточный риск раздельных ref.
К-17: н/п — станционная дверь, продуктовая модель 188 не объявлена.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit247b-2` rc 0; полный вывод без удаления строк:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit247b-2	db3b81eeb90fd8c6c38a7c29121058e36244076c
critic	openai-codex/gpt-6.1-terra	allowed	Crit247b-2	db3b81eeb90fd8c6c38a7c29121058e36244076c
```
