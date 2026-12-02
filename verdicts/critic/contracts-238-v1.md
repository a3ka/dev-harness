accept
OBJECT=47468302db66d4d39ce329b10430e508b2831112

СУД: repo=dev-harness; предмет=238; фаза=v1 (суд контракта ДО заморозки); роль=critic; вызов=1/3 (полный; первый суд нового предмета — предыдущих вердиктов 238 нет; прежний запуск Crit238a закрылся без вердикта из-за отсутствия этой записи — obryv_bez_verdikta, круг не тратится, освобождён --osvobodit); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit238b; модель-факт=openai-codex/gpt-6.1-terra; SHA=47468302db66d4d39ce329b10430e508b2831112; предыдущий=нет; исключение=нет

## Область и независимость

Автор Architect238b (Sol), судья Crit238b (Terra). Назначение critic в config/agent_models.json: apex-sol → gpt-terra; проверку факта по трассе и дополнение HANDOFF выполняет оркестратор. Судим закоммиченный OBJECT, контракт и батарею до реализации. Отдельная SSH-копия с HEAD=OBJECT и полученными frozen-тегами использована для дверей; вторая временная копия — для контрольных дефектов. Рабочий production для 238 ещё не реализован: его red-before не объявляется production-дефектом 238.

Слово R-0429 из задания: только конфликт ci.yml, регенерация и успешный check; иной конфликт — отказ, авторитет списка — main. И1–И5 контракта удерживают эту границу, прежние identity/frozen/sanctions и отсутствие push; 167 — другой переход. Генератор и предшествующая дверь изучены. Риск — безопасность main. Снимок source.json и live-census сверяют 128 источников и 73 пересечения, включая высшие 016/5, 022/1, 065/1, 086/1, 094/2, 099/1, 168/1, 236/1. Три зоны покрывают контракт и батарею, production-дверь и CI-проводку. SourceCanon не объявлен, архитектура 188 не применяется.

## Команды и наблюдения

- `git switch -c wip/238/critic 47468302db66d4d39ce329b10430e508b2831112` → rc 0; `git rev-parse HEAD` → OBJECT; `bash scripts/pre_judge.sh setup --repo <своя-копия> --object 47468302db66d4d39ce329b10430e508b2831112 --subject 238 --role critic` → rc 0, `JUDGE_BRANCH=wip/238/critic`.
- В собственной копии `git fetch origin --tags --force` → rc 128, `fatal: 'origin' does not appear to be a git repository`. В SSH-клоне внутри копии тот же fetch → rc 0; двери с frozen-реестром выполнялись там, не на неполном наборе тегов.
- `VALIDATE_STD_SHELLCHECK=… SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 bash scripts/check_sdacha.sh <SSH-клон> contracts/238-land-generated.md --run` → rc 0, `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`. Заявленный rc совпал.
- `bash scripts/check_precision_gate.sh . contracts/238-land-generated.md` → rc 0, `OK`; `bash scripts/check_provodka.sh --grammar . contracts/238-land-generated.md` → rc 0, без вывода; `VALIDATE_STD_SHELLCHECK=… bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md` → rc 0, `КРИТИК: дверь зелёная`. В pre_critic: предпосылки settings=2, архитектура 187а пропущена штатно, красные проверки модели угроз/потолков/проводки/сдаточного листа сработали. Двери запускались по одной; сдаточный лист также исполнил свои 11 дверей.
- B = `bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh`: `B --sintaksis` с настоящим shellcheck → rc 0; `B --catalog` → rc 0, `КЛЕТКИ 15 МУТАЦИИ 7 СВЯЗИ 11`; `B --model` → rc 0, `КЛЕТКИ 15 КРАСНЫХ 0`; `B --stabs` → rc 0, `МУТАЦИИ 7 ЖИВЫХ 0`; `B --repo .` → rc 1, `КЛЕТКИ 15 КРАСНЫХ 11`. Все четыре ordinary-контроля зелёные; красное реальной двери — отсутствие нового разрешения либо неубранный merge.
- `python3 -B fixtures/workshop_project/land_generated_238/context.py --live` → rc 0, `ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73`.

Сырой отличающий вывод `B --stabs` (в каждой мутации дополнительно clean-merge/identity/sanctions/frozen = ok):
```
STAB without-check caught links=check-fails,check-before-commit
STAB without-paragraph caught links=generated-only
STAB theirs caught links=generated-only
STAB ours caught links=generated-only
STAB branch-list caught links=branch-list
STAB any-file caught links=mixed-conflict,registry-conflict
STAB without-abort caught links=mixed-conflict,write-fails,check-fails
МУТАЦИИ 7 ЖИВЫХ 0
```
В частности, theirs/ours краснеют на `merged-canonical-bytes,check-before-commit,real-generator-check`; branch-list и any-file — на ложном успехе/отсутствии отката; without-abort — на `index-tree-rollback,index-rollback,worktree-rollback,clean-refusal,merge-aborted`. Входы и ожидания 15 клеток прочитаны в probe.py: в том числе mixed и branch-list имеют реальный другой конфликт; registry-conflict изменяет одну общую строку; manual-generated портит generated-блок; write/check-fails вводят отказ только на слитом входе; check-before-commit использует pre-commit-свидетель; future-refs добавляет теги; generated-sanctions и equivalent-registry — положительные пары; остальные четыре — прежние контроли. Ожидания состояния до субъекта берутся из настоящего Git; канонические байты и TRACE — отдельные значения в памяти.

## Собственные контрольные дефекты

В одноразовой копии `python3 -B attack_controls.py` → rc 0: скрипт по очереди заменял в fixture-модели существующий вызов `--write` на `:`, вызов `--check` на `:`, значение TRACE на пустое и запускал все 15 клеток; он печатал следующие сырые отличающие строки (обычные контроли во всех трёх случаях `ok`):
```
CONTROL_DEFECT no-write
CASE generated-only KRASNO subject_rc=1 rc,main-transition,ordered-parents,landed-line,merge-identity,subject,resolution-paragraph,merged-canonical-bytes,check-before-commit,branch-removed
SUBJECT_STDERR ОТКАЗ: merge --no-ff wip/238/implementer отказал — конфликт или иная ошибка git (LAND_GENERATED: CHECK_FAILED)
CASE check-before-commit KRASNO subject_rc=1 rc,main-transition,ordered-parents,landed-line,merge-identity,subject,resolution-paragraph,merged-canonical-bytes,check-before-commit,branch-removed
CASE future-refs KRASNO subject_rc=1 rc,main-transition,ordered-parents,landed-line,merge-identity,subject,resolution-paragraph,merged-canonical-bytes,check-before-commit,branch-removed
CASE generated-sanctions KRASNO subject_rc=1 rc,main-transition,ordered-parents,landed-line,merge-identity,subject,resolution-paragraph,merged-canonical-bytes,check-before-commit,sanctions-verbatim,branch-removed
CASE equivalent-registry KRASNO subject_rc=1 rc,main-transition,ordered-parents,landed-line,merge-identity,subject,resolution-paragraph,merged-canonical-bytes,check-before-commit,branch-removed
CONTROL_DEFECT no-check
CASE generated-only KRASNO subject_rc=0 check-before-commit
CASE check-fails KRASNO subject_rc=0 rc,no-false-landed,legacy-refusal,head-rollback,index-tree-rollback,index-rollback,worktree-rollback,branch-preserved
CASE check-before-commit KRASNO subject_rc=0 check-before-commit
CASE future-refs KRASNO subject_rc=0 check-before-commit
CASE generated-sanctions KRASNO subject_rc=0 check-before-commit
CASE equivalent-registry KRASNO subject_rc=0 check-before-commit
CONTROL_DEFECT empty-trace
CASE generated-only KRASNO subject_rc=0 resolution-paragraph
CASE check-before-commit KRASNO subject_rc=0 resolution-paragraph
CASE future-refs KRASNO subject_rc=0 resolution-paragraph
CASE generated-sanctions KRASNO subject_rc=0 resolution-paragraph
CASE equivalent-registry KRASNO subject_rc=0 resolution-paragraph
```

В той же одноразовой копии `python3 -B attack238.py` → rc 0: замена существующего `|| lg_refuse 'COMMIT_FAILED'` на `|| exit 1`; затем все клетки, затем разрешённый не-злонамеренный отказ pre-commit hook на generated-only. Сырой вывод:
```
CONTROL_DEFECT: commit failure skips existing lg_refuse/merge --abort
CASE generated-only ok subject_rc=0
CASE mixed-conflict ok subject_rc=1
CASE write-fails ok subject_rc=1
CASE check-fails ok subject_rc=1
CASE registry-conflict ok subject_rc=1
CASE manual-generated ok subject_rc=1
CASE branch-list ok subject_rc=1
CASE check-before-commit ok subject_rc=0
CASE future-refs ok subject_rc=0
CASE generated-sanctions ok subject_rc=0
CASE equivalent-registry ok subject_rc=0
CASE clean-merge ok subject_rc=0
CASE identity ok subject_rc=1
CASE sanctions ok subject_rc=0
CASE frozen ok subject_rc=1
BATTERY failures= {}
COMMIT_REJECTED rc= 1 MERGE_HEAD rc= 0 HEAD_UNCHANGED= True
STDERR:
```

## Остатки и советы

СОВЕТ contracts/238-land-generated.md:41 — К-08/К-09. И5 обещает rollback и при отказе коммита, но существующая батарея не инъецирует этот отказ: контрольный дефект выше оставляет MERGE_HEAD и проходит все клетки. Честная fixture-модель вызывает lg_refuse и такой дефект не содержит; production после freeze ещё отсутствует. По действующей station policy `testFinding=residual` это ОСТАТОК, не FAIL: очередь architect — добавить различающую клетку отказа коммита и адресный контрольный дефект без изменения И5; содержательную честность production проверяет reviewer (а также adversary рискового предмета). Пустой stderr дефектной модели — дополнительное наблюдение, не отдельное обязательство.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; pre_critic rc 0; precision rc 0; grammar rc 0
К-02: чисто — вход R-0429 в задании, И1–И5 и раздел НЕ ЗАЩИЩАЕТ контракта; sourceCanon не объявлен
К-03: чисто — контракты 016/022/065/069/167/236, source.json и live-census rc 0
К-04: чисто — три ЗОНА и context.py --live rc 0, 73 объявления
К-05: чисто — раздел Приёмка, B --repo/--model/--stabs и двери с rc
К-06: чисто — probe.py обрабатывает исключения как rc 2; --repo не подменяется моделью
К-07: чисто — B --model rc 0, 15 клеток; Git и генератор настоящие
К-08: чисто — B --stabs rc 0; остаток отказа коммита назван выше по policy residual
К-09: чисто — входы 15 клеток probe.py; остаток отказа коммита назван выше по policy residual
К-10: чисто — probe.py World.judge, родители, identity, след, байты, состояние и hook
К-11: чисто — снимки files_before/index_before/tree_before и expected_ci до execute
К-12: чисто — настоящий Git plumbing и gen_ci_steps --check; YAML-парсер не вводится
К-13: н/п — секреты и внешние credential-строки предметом не вводятся
К-14: чисто — equivalent-registry, ordinary-контроли и честная модель B --model rc 0
К-15: чисто — B --catalog 15/7/11 и live-census 128/73
К-16: чисто — риск безопасности main и раздел модели угроз contracts/238-land-generated.md
К-17: н/п — станционный Git-процесс, продуктовая модель 188 не объявлена
