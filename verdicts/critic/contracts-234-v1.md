accept
OBJECT=fdc41792f703478b684508bd5fa9a4087620e3fa
СУД: repo=dev-harness; предмет=234; фаза=контракт; роль=critic; вызов=2/2 (исправительный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit234d; SHA=fdc41792f703478b684508bd5fa9a4087620e3fa; предыдущий=FAIL fca81edd1; исключение=нет
консолидация формы: имя v1 вместо v2 (Crit234b) и грамматика карты К-03/К-07/К-14/К-15, SANKCIJA владельца через консультанта m3163

## Область и результат

Повтор только по трём открытым классам и зависимому регрессу, не новый полный суд. Предыдущий вердикт проверен по sha256 `9d4cc5dabf3e8ef90e7af403f9b4d836a544e9f2e8af67e7277f4a451eb41ecb`. Автор коммита OBJECT — architect. История предыдущего вызова доступна как `history://Crit234`. Запись фактической модели, трасса и независимость ещё подлежат сверке оркестратором до материализации вердикта; совпадение модели само по себе не отказ. Решение относится только к OBJECT.

К-08/К-09: прежняя мутация `tokens('back', txt)` → `txt.count('Complior-back')` воспроизведена в отдельном временном worktree на fca81edd1 и на новом OBJECT: соответственно 34/34 зелёных и 3 красных из 37. Прежняя мутация внесена в каталог как `fixed-dashboard-back` и отдельно поймана всеми тремя новыми клетками. Соседняя замена источника `tokens('back', txt)` → `tokens('mob', txt)` краснит переименованный back; честная эквивалентная конфигурация проходит `--model`. Новый предикат принимает также прежний признак-приманку как обычный текст: `dashboard-back-legacy-negative` зелёная на честной модели и красная на возврате литерала. Исходный временный worktree удалён.

К-04: `contracts/234-vynos-zashityh-znachenij.md:49-64,95-130`: миграция 161, 090, 997, 085, 080, 093 и перепин 074 назначены единственному implementer, их пути включены в зоны и census пересечений. Сверены живые `git show frozen/contracts/085/2^{commit}:contracts/085-cikl-perezapuska-repo.md`, 090/1, 997/1 и 161/1; они сохраняют полные старые сценарии и внешность state, а 085/2 дополнительно требует полномочного перехода снимков. Контракт требует v+1 140, 016, 085, 090 до freeze, затем ленд 231/228, реализацию, миграцию и общий регресс. Выдача этих будущих санкций не имитируется.

К-02: `contracts/234-vynos-zashityh-znachenij.md:7,19,73` и `audit_source.py`: полный источник присутствует с заявленным sha256; каждая непустая строка отображена на выбранные пункты либо обоснованный остаток, смешанные строки содержат обе части. Проверены содержимое и карта, не только хеш. `corrections.py` отвергает изменённый источник/пин и пропуски строк, эквивалентный JSON зелёный.

## Карта классов

К-01: чисто — сдаточный лист rc 0 и pre_critic rc 0; сырой вывод ниже.
К-02: чисто — вход audit-station.md и audit_source.py; sha256 и corrections rc 0.
К-03: без изменений с вызова 1 — затронутые переходы 085/090 сверены живыми frozen.
К-04: чисто — зоны и census строк 49–64, 95–130; precision rc 0; frozen 085/090/997/161.
К-05: без изменений с вызова 1.
К-06: без изменений с вызова 1.
К-07: чисто — по дельте: --model rc 0, --repo . rc 1 на 32/37 до реализации.
К-08: чисто — исходная мутация и соседняя мутация красные после исправления; --stabs rc 0.
К-09: чисто — входы back-tokens/back-renamed/back-legacy-negative; честная модель зелена, возвращённый литерал красен.
К-10: без изменений с вызова 1 — кроме новых проверок полного результата потоков в probe.py:118–126.
К-11: без изменений с вызова 1.
К-12: без изменений с вызова 1 — --sintaksis rc 0.
К-13: н/п — секретные входы и публикация секретов не предмет дельты.
К-14: чисто — по дельте: corrections rc 0, --model rc 0, честная переименованная конфигурация и старый токен-приманка зелёные.
К-15: чисто — по дельте: --sintaksis rc 0: 37 клеток, 16 стабов, 21 связь; corrections и источник ниже.
К-16: без изменений с вызова 1.
К-17: н/п — архитектура 188 и sourceCanon не объявлены.

## Сырой вывод и коды

`bash scripts/check_sdacha.sh . contracts/234-vynos-zashityh-znachenij.md --run`:
`bash scripts/pre_critic.sh --repo . contracts/234-vynos-zashityh-znachenij.md`:

```
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=3
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
rc=0
```

`pre_judge.sh verdict --repo <своя-копия> --file <абсолют-вердикта>`: `VERDICT_BRANCH=wip/234/critic`, rc 0.

```
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)
rc=0
```
Среда команд: `TMPDIR=/tmp/dev-harness-verify`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Краткое имя W — `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh`. Пропуск вывода каталога JSON в этом документе явно отмечен: полный фактический stdout `--catalog` — artifact://433 (начинается sha256sum и содержит полный JSON); rc 0. Это не новый файл-источник.

```
$ sha256sum fixtures/workshop_project/vynos_znachenij_234/audit-station.md
4b9b96b58ef6b5209ebd152ba6d0f943545399f44d8af7f49d9610c52f750147  fixtures/workshop_project/vynos_znachenij_234/audit-station.md
rc=0
$ python3 -B fixtures/workshop_project/vynos_znachenij_234/corrections.py
AUDIT equivalent JSON GREEN
AUDIT changed-source RED AUDIT_SOURCE_SHA256
AUDIT omitted-selected-line RED AUDIT_MAP_DRIFT
AUDIT omitted-residual-line RED AUDIT_MAP_DRIFT
AUDIT changed-source-pin RED AUDIT_MAP_DRIFT
rc=0
$ W --sintaksis
FORMAT 0 CATALOG 0 CELLS 37 STABS 16 LINKS 21
rc=0
$ bash scripts/check_precision_gate.sh . contracts/234-vynos-zashityh-znachenij.md && bash scripts/check_provodka.sh --grammar . contracts/234-vynos-zashityh-znachenij.md
OK
rc=0
```

```
$ W --model
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
OK dashboard-back-tokens
OK dashboard-back-renamed
OK dashboard-back-legacy-negative
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
KLETKI 37 KRASNYH 0
rc=0
```

```
$ W --stabs
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
OK dashboard-back-tokens
OK dashboard-back-renamed
OK dashboard-back-legacy-negative
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
RED profile-schema
LINK unregistered-profile profile-schema RED
RED screen-model
LINK fixed-screen-model screen-model RED
RED screen-family
LINK fixed-screen-model screen-family RED
RED screen-remote
LINK fixed-screen-remote screen-remote RED
RED screen-remote
LINK fixed-screen-path screen-remote RED
RED screen-remote
LINK fixed-screen-blob screen-remote RED
RED groups-caps
LINK fixed-cap groups-caps RED
RED groups-limit-low
LINK fixed-cap groups-limit-low RED
RED groups-mob
LINK fixed-project groups-mob RED
RED groups-duplicate
LINK duplicate-groups groups-duplicate RED
RED dashboard-tokens
LINK fixed-dashboard-tokens dashboard-tokens RED
RED dashboard-back-tokens
LINK fixed-dashboard-back dashboard-back-tokens RED
RED dashboard-back-renamed
LINK fixed-dashboard-back dashboard-back-renamed RED
RED dashboard-back-legacy-negative
LINK fixed-dashboard-back dashboard-back-legacy-negative RED
RED dashboard-back-renamed
LINK fixed-dashboard-probe-back dashboard-back-renamed RED
RED dashboard-repos
LINK fixed-dashboard-pr dashboard-repos RED
RED state-default
LINK tmp-state state-default RED
RED state-override
LINK tmp-state state-override RED
RED state-recover
LINK no-recovery state-recover RED
RED marker-loop
LINK legacy-loop marker-loop RED
RED marker-peak
LINK legacy-peak marker-peak RED
STABY 16 SVJAZI 21 ZHIVYH 0
rc=0
```

```
$ W --repo .
RED screen-model
RED screen-family
RED screen-remote
RED screen-ssh
RED screen-scp
OK screen-foreign
OK screen-oldmodel
RED screen-missing
RED screen-badblob
OK screen-ordinary
RED dashboard-tokens
RED dashboard-repos
RED dashboard-project-session
RED dashboard-plan
RED dashboard-default-file
RED dashboard-back-tokens
RED dashboard-back-renamed
RED dashboard-back-legacy-negative
RED groups-caps
RED groups-harness
RED groups-mob
RED groups-back
RED groups-bad
RED groups-duplicate
RED groups-limit-low
OK groups-limit-high
RED state-default
RED state-xdg
RED state-override
RED state-recover
RED state-live
RED state-missing-manifest
RED state-inside
OK marker-restart
RED marker-loop
RED marker-peak
RED profile-schema
KLETKI 37 KRASNYH 32
rc=1
```

Мутация до исправления выполнена из временного worktree на fca81edd1 командой `PYTHONPATH=fixtures/workshop_project/vynos_znachenij_234 TMPDIR=/tmp/dev-harness-verify python3 -B -c "import build,probe; r=probe.execute(build.ROOT,True,list(probe.CELLS),(build.TABLO,\"tokens('back', txt)\",\"txt.count('Complior-back')\")); print('MUTATION BEFORE KLETKI',len(r),'KRASNYH',sum(not x for x in r.values())); raise SystemExit(int(not all(r.values())))"`:

```
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
MUTATION BEFORE KLETKI 34 KRASNYH 0
rc=0
```

```
$ python3 -B fixtures/workshop_project/vynos_znachenij_234/corrections.py --back-attack
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
RED dashboard-back-tokens
RED dashboard-back-renamed
RED dashboard-back-legacy-negative
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
MUTATION back configured tokens -> legacy literal; KLETKI 37 KRASNYH 3
rc=1
```

Соседняя мутация на новом OBJECT: `PYTHONPATH=fixtures/workshop_project/vynos_znachenij_234 TMPDIR=/tmp/dev-harness-verify python3 -B -c "import build,probe; r=probe.execute(build.ROOT,True,['dashboard-back-renamed'],(build.TABLO,\"tokens('back', txt)\",\"tokens('mob', txt)\")); print('MUTATION back->mob KLETKI',len(r),'KRASNYH',sum(not x for x in r.values())); raise SystemExit(int(not all(r.values())))"`:

```
RED dashboard-back-renamed
MUTATION back->mob KLETKI 1 KRASNYH 1
rc=1
```

## Не проверено

Полные production-регрессы и установка/остановка живой станции не запускались: они относятся к реализации после freeze и полномочных переходов. Не пересуждены неизменённые поверхности первого полного суда. Первый вызов pre_critic с недостаточным лимитом 120 секунд прерван по timeout после шести `ok`; это не предметный красный результат.
