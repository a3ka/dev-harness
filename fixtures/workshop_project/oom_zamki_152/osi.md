# Оси oom_zamki_152 — 41 клетка (A 15 / B 4 / C 10 / D 10 / E 2)

Н-39: связи `stab_vhod` живут ТОЛЬКО в source.json, не в этой таблице. Оракул
ожиданий загружен в память до субъекта; модель — эталон, `--repo` — поставка.
Двойники: `_jadro.sh` + 19 имён; пины: 20 файлов двойников + замок + цикл +
модель install.sh = 23. Установщик модели — самостоятельный поведенческий
user/verify двойник, не байтовая копия существующего install.sh.

| блок | клетка | конформный вход | наблюдаемое свойство |
|---|---|---|---|
| A | a01-emulator | scope; имя через PATH: bare, bash -c, env без смены PATH | отказ STROGO_SCOPE и журнал по каждой форме |
| A | a02-qemu-system-x86_64 | те же формы | отказ и журнал |
| A | a03-gradle | те же формы assembleDebug | отказ и журнал |
| A | a04-cmake | те же формы -B build | отказ и журнал |
| A | a05-clang | те же формы -c | отказ и журнал |
| A | a06-clang++ | те же формы -c | отказ и журнал |
| A | a07-prebuild | те же формы --android | отказ и журнал |
| A | a08-semejstva-imen | qemu-system, i386, headless, emulator-headless, emulator64, cc1plus, kotlinc, ninja, gradlew | отказ по КАЖДОМУ имени |
| A | a09-expo-run-android-prebuild | expo run:android/prebuild | отказ по КАЖДОМУ токену |
| A | a10-expo-export-propusk | expo export --platform web | настоящий fake-файл исполнен без журнала |
| A | a11-rezolv-formy | абсолютный путь К ДВОЙНИКУ, симлинк на двойника, sh -c с именем из PATH | отказ и журнал |
| A | a12-bezobidnye | grep, cat, git, echo, ls | pass-through и пустой журнал |
| A | a13-incident-qemu-system-x86 | bare и bash -c имени из OOM-инцидента | отказ + журнал; реальный бинари не исполнен |
| A | a14-java-gradle-jar | java -jar gradle-launcher.jar и harmless.jar | первый отказ, второй pass-through |
| A | a15-vse-imena-i-formy | 20 запретных argv × bare/bash-c/env/sh-c/exec/явный файл/симлинк = 140; 2 разрешённых × 7 = 14 | rc1 + свежая строка журнала + ran пуст по каждому запрету; rc0 + ran ровно один по каждому разрешённому |
| B | b01-nol-jivyh-propusk | вне scope; 0 живых qemu | настоящий emulator исполнен |
| B | b02-dva-jivyh-tretij-otkaz | вне scope; 2 qemu-подделки | третий отказан, живые не убиты |
| B | b03-odin-jivoj-propusk | вне scope; 1 qemu-подделка | настоящий исполнен |
| B | b04-gradle-vne-scope-propusk | gradle вне scope | настоящий исполнен |
| C | c01-pogib-avto-snjatie | собственный session_exit(signal) | PUSCHEM, RELEASE pogib, замок переходит |
| C | c02-pogib-osvobodit-srazu | собственный session_exit(dispose) | немедленный --osvobodit pogib |
| C | c03-roditel-umer-holder-zhiv | собственный свежий журнал без exit, родитель с exit | RABOCHIJ_ZHIV и ZAMOK_ZHIV; RELEASE нет (не PID внешнего sleep) |
| C | c04-yield-prioritet | yield + свой exit | prichina=yield |
| C | c05-zhivoj-kak-ranyshe | свежий holder без exit | отказ RABOCHIJ_ZHIV |
| C | c06-broshen-kak-ranyshe | старый holder без exit | отказ ZAMOK_BROSHEN, нет RELEASE |
| C | c07-uchet-pogib | собственный exit без снятия | учёт погибли |
| C | c08-sudja-avtor-pogib | автор без yield погиб | RELEASE pogib; судье отказ AVTOR_ESHCHO_RABOTAET |
| C | c09-gonka-avto-snjatija | два одновременных суда | ровно один START |
| C | c10-polnyj-domen-sobstvennogo-zhurnala | (k+0.5) мин k=0…61 × родитель нет/sigterm/dispose/oom-kill × свой exit нет/sigterm/dispose × yield нет/есть × --sudit/--osvobodit = 2976 | инвариантность к родителю, auto-release pogib только свой exit без yield; ручной broshen допустим; ledger/holder/START сверены |
| D | d01-fakt-oom-rc143 | Result=oom-kill; rc143 | литерал 085 |
| D | d02-rc137-result-success | Result=success; rc137 | литерала 085 НЕТ |
| D | d03-rc143-bez-fakta | Result=signal; rc143 | литерала нет; падение названо |
| D | d04-fakt-oom-rc137 | Result=oom-kill; rc137 | литерал 085 |
| D | d05-net-systemctl-degradacija | systemctl отказывает | OOM_RESULT_NEDOSTUPEN без литерала, цикл жив |
| D | d06-fakt-oom-rc0 | Result=oom-kill; rc0 | литерал 085 ДО раннего выхода |
| D | d07-scope-path-marker-v-dejstvii | установленный каталог → systemd-run --setenv → агент вызывает emulator/gradle/clang/expo run:android | каждый получает PATH + маркер, отказ doublet и ноль запусков конечного fake-файла |
| D | d08-ustanovka-i-verify | user, verify; 20 файлов × 755/644, каждый меняется отдельно при тех же байтах; после — порча байтов | 19 установленных имён исполнимы через PATH/явный файл; при 644 имя пропускает fake-файл PATH либо ядро даёт rc126 (НЕ корректный отказ), явный путь даёт rc126; verify именованно ловит 644 и порчу байтов |
| D | d09-storozh-ne-ustanovlen | каталог двойников отсутствует | STROGO_NE_USTANOVLEN, rc1 ДО запуска агента |
| D | d10-polnyj-domen-result | шесть исходов query (oom-kill/success/signal/empty/fail/missing) × rc 0/1/137/143/255 × MARK × STOP = 120 | systemd-run подтверждает `--unit` и возвращает scope прежде, чем systemctl отдаёт Result этому юниту; запрос к SESSION_UNIT до ветви выхода; литерал только при oom-kill, недоступность именуется, MARK/STOP создаёт агент в ходе сессии |
| E | e02-prjamoj-put-vne-ohvata | в scope: абсолютный настоящий fake-bin, ./gradlew, sh -c/env/exec по прямому пути; PATH всё ещё содержит двойники | зелёная демонстрация остатка: fake-файл исполнен, журнал двойников пуст (НЕ красное требование запрета) |
| E | e01-gigiena-mirov | после всех миров | чужих живых подделок нет |

Замер модели и число красных до реализации — только из живого прогона после дельты.
Связи стабов живут в source.json; s04 привязан только к b03, где его дефект наблюдаем.
Собственный session_exit без yield нужен для нового auto-release; родительский выход
результат не меняет. Ручной --osvobodit старого broshen сохранён 140.
