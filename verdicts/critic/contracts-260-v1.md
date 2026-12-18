accept
OBJECT=af96eb1706ff5ef5562e27efa6a3f1c54101f12a
СУД: repo=dev-harness; предмет=260; фаза=контракт v1; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit260; модель-факт=openai-codex/gpt-6.1-terra; SHA=af96eb1706ff5ef5562e27efa6a3f1c54101f12a; предыдущий=нет; исключение=нет

## Вывод

Предмет — закоммиченный контракт и красная батарея, не будущая production-реализация. Блокирующего нарушения не установлено. Замена frozen L2-отказа, уставные тексты, строка плана и публикация акта требуют отдельных решений владельца; этот accept их не выдаёт.

СОВЕТ contracts/260-dver-arhitektury-l2-vneshnij-objekt.md:70 — фактический вывод красной батареи не содержит объявленного `SUBJECT_MISSING`: L2-входы получают `EVIDENCE_ARGUMENT_INVALID`, внешние формы — usage прежнего pre_judge с rc2, R-исключение — `CRITIC_VERDICT_INVALID`. Это краснота отсутствующего нового production, не доказательство названного маркера. По действующей judges.policy.testFinding=residual замечание к тесту при честном прежнем production не блокирует.
ОСТАТОК: расхождение заявленного и фактического диагноза красной батареи; К-15; architect исправляет, reviewer ловит.

## Карта классов

К-01: чисто — `check_sdacha.sh ... --run` rc0, 10 дверей и 17 классов.
К-02: чисто — вход: R-1126 и предмет И1–И6, собственная публикация акта вне кандидата.
К-03: чисто — вход: явная адресная замена 252 и owner-решение до freeze; diff frozen-поверхностей пуст.
К-04: чисто — вход: зоны контракта, созданный context и адресные зоны исполнителей; precision-gate rc0.
К-05: чисто — вход: rc-команды §Приёмочный критерий; отдельная последующая проверка spawn/RELEASE независимыми судьями.
К-06: чисто — вход: И4 и И6 различают rc2 инфраструктуры и предметный отказ.
К-07: чисто — `real_checker.py --repo /tmp/dev-harness-verify/orch/arch63/repo` rc0, начальная L2-ошибка и финальный контроль PASS; это не акт.
К-08: чисто — `--stabs` rc0, 15/15; две собственные мутации ниже.
К-09: чисто — вход: схема акта, фаза и исключения И1–И2; фиксированные проверки чужих PR/head и R-формы в батарее.
К-10: чисто — вход: probe.py проверяет merge-родителей, argv, причины и fingerprint; собственная CI-мутация ниже.
К-11: чисто — вход: probe.py сохраняет fingerprint и ожидания до субъекта; pinned.py читает BASE по SHA.
К-12: чисто — вход: schema 2020-12, Git plumbing и реальный checker отдельно от fake-node.
К-13: н/п — секретные входы не входят в предмет; подмена инструментов и owner-канала отдельно названа TCB.
К-14: чисто — `--stabs` rc0, все 15 HONEST_NEIGHBOR True.
К-15: чисто — независимый AST-подсчёт CELLS 36+7 и LINKS 15; остаток диагностики до production назван выше.
К-16: чисто — вход: рисковая авторизация, модель угроз и owner-канал §Модель угроз.
К-17: н/п — станционная дверь, не новая операция продуктовой архитектуры.

## Атаки

`B --stabs` rc0: 43 CELL OK, 15 строк `NAMED_RED True HONEST_NEIGHBOR True`, `FAILURES 0`. `B --repo .` rc1: 28 RED; старые L1/L2/L3-отказы сохранены; реальные причины указаны в остатке, а не выданы за SUBJECT_MISSING.

В одноразовом клоне с отдельным Git на OBJECT выполнен `python3 -B attack260.py` rc0: в копии модели поочерёдно удалено сравнение `pr` у отбора акта и условие отказа красного check-run. Сырой результат:
```
foreign-pr l2-other-pr-record oracle_ok= False rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 48bbbcea6f086fe1872064edde7caa44f6096e5b\n' stderr= ''
foreign-pr l2-owner oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head c5be126d7e49c786623faf172bd11956e30c26de\n' stderr= ''
red-files l2-files-stale oracle_ok= False rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head acf4de72f72626d80cbaa19f301491274130a10d\n' stderr= ''
red-files l2-owner oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head acf4de72f72626d80cbaa19f301491274130a10d\n' stderr= ''
```
Оракул отверг обе мутации, честный сосед прошёл; это не запуск production.

В том же одноразовом клоне `python3 -B fixed260.py` rc0: неизменный Git-мир чужого PR до и после добавления аннотированных будущих frozen/contracts/260/98 и frozen/contracts/998/98; fingerprint обоих деревьев сравнивался с сохранённым до субъекта:
```
before head 3f40bf89b3227077aabebb862742f12a28b0304a rc 1 stdout 'L2_OWNER_APPROVAL_BINDING_MISMATCH\n' stderr '' effect_unchanged True
after head 3f40bf89b3227077aabebb862742f12a28b0304a rc 1 stdout 'L2_OWNER_APPROVAL_BINDING_MISMATCH\n' stderr '' effect_unchanged True
honest neighbor True
```
Честный сосед — l2-source-ancestor с более поздней публикацией. Отдельный `python3 -B tag260.py` rc0 сравнил положительный и отрицательный случаи на вновь построенных мирах до/после тегов; из-за новых SHA это не доказательство побайтовой идентичности их вывода.

## Проверено

- `pre_judge.sh setup --repo "$PWD" --object af96eb1706ff5ef5562e27efa6a3f1c54101f12a --subject 260 --role critic` rc0.
- `check_sdacha.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md --run` rc0; внутри последовательно модель, стабы, production, каталог, синтаксис, context, регрессия 252, spec, grammar, threat с заявленными rc.
- `check_precision_gate.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md` rc0, `OK`.
- Git diff BASE..OBJECT для 252-fixture, contracts/252-architecture-actors.md, AGENTS.md, roles, scripts, registry пуст, rc0.
- Независимый Python AST-счёт: 36 основных и 7 внешних клеток, 15 links.
- `real_checker.py` rc0: начальная проверка rc1, L2/moduleBoundaries; snapshot rc0; финальный контроль rc0 и baseline PASS. Настоящее owner-разрешение не утверждается.
- Load1 6.57 перед сдачей, диск 69%; тяжёлые проверки последовательно.

Полный вывод `bash scripts/models_actual.sh --tsv --bind --session Crit260` rc0:
```
critic\topenai-codex/gpt-6.1-terra\tallowed\tCrit260\taf96eb1706ff5ef5562e27efa6a3f1c54101f12a
critic\topenai-codex/gpt-6.1-terra\tallowed\tCrit260\taf96eb1706ff5ef5562e27efa6a3f1c54101f12a
```

## Не проверено

Живой GitHub ruleset, реальный owner-акт и реальный merge не трогались; production 260 ещё отсутствует. Обычный внешний spawn/START/RELEASE должен быть предъявлен adversary/reviewer после реализации; author fixture сама этого не доказывает. Состояние HANDOFF оркестратора и сверка записи счёта в нём в изолированной копии не наблюдались.
