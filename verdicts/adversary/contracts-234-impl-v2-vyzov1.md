ESCALATE
OBJECT=0e78e748c18f352a981f5cab01697dc47f4e5d73
СУД: repo=dev-harness; предмет=234; фаза=реализация v2; роль=adversary; вызов=1/1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary234n; модель-факт=openai-codex/gpt-6.1-terra; SHA=0e78e748c18f352a981f5cab01697dc47f4e5d73; предыдущий=critic accept verdicts/critic/contracts-234-v2.md 44438c93e; исключение=нет. Scoped; рисковый класс; повтор после обрыва Adversary234m без вердикта. Миграция: Implementer234m; контракт: Architect234. `models_actual.sh --tsv --bind --session Adversary234n` rc 0: назначение и SHA совпадают.

## БЛОК-СРЕДЫ

Нельзя завершить именно исполнительный суд мутации мира 140 в разрешённой копии. СРЕДА-КОМАНДА: `python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence "$PWD/.adv234-scratch/evidence"`. СРЕДА-RC: 2. Вывод: `NOT_IMPLEMENTED: UNSAFE_SESSION_ROOT: physical parent outside world: /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok -> /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok`. Проверка отказывает до исполнения клеток; снятие профиля 140 и соседние входы этим запуском не судятся. Менять разрешённый корень или дверь нельзя. Это не FAIL и не доказательство корректности; accept не объявляется.

Поправка к заданию: `/tmp/dev-harness-verify/local_h234.log` содержит `HEAD=440f8fcd02fb10dbee430ce697c75f95e83d4128`, а не OBJECT; указанный там `F0_RESULTS CHECKS=33 BAD=0` — свидетельство для более раннего носителя, не собственный прогон OBJECT. CI PR #1597 run 46968905964 на OBJECT имеет success, в том числе успешный lane l4, содержащий зарегистрированную команду 140; это не наблюдение конкретной мутации. Контрпример без профиля и мутация удаления `harness.project.json` в 140 остались непроверенными. Нужен запуск в допускаемой среде с отдельным протоколом каждой клетки и честным контролем.

## Дельта, размещение, носитель

`git diff 3a44101a3 7ec657fab`: только три разрешённых файла, +23/-1; commit 7ec657fab author и committer implementer. 172 добавляет создание `harness/config` и копирование groups; 140 заранее читает два необязательных установочных источника и добавляет их в список копирования в install; 185 создаёт `harness/config` и копирует groups перед снимками. Клетки, CASES и ожидания диффом не удалены и не переименованы. `scripts/zamok_predmeta.sh:291` читает `../config/subject-groups.json` от scripts, `.omp/extensions/spawn-guard.ts:237` читает профиль двумя уровнями выше расширения, `scripts/profile_resolver.sh:64,376` — профиль переданного корня. Пути 172/185 и 140 соответствуют расположению; источник 140 фиксируется до исполнения hook.

`git rev-parse` блобов OBJECT и frozen/234/2 для контракта одинаков: `3934b8377d8c4c568156d776e74fc23b4eefc5b3`; SDACHA на OBJECT и c2478996f одинаков: `a78e30636efce2735739433f2710049d18222eb9`. `git diff --name-status c2478996f OBJECT` — 42 пути, включая три мира, два файла 175 и один 083; остальные относятся к линии 234 и её вызывающим клеткам. `git show --stat e156c44a2` — только model.py/probe.py табло 175; `git show --stat 83e2271b6` — только red_ci_a_083.sh; с тремя мирами и production 234 не пересекаются. `gh pr view 1597 -R a3ka/dev-harness --json headRefOid,statusCheckRollup` и `gh run view 46968905964 -R a3ka/dev-harness --json conclusion,headSha,jobs`: head OBJECT, success. `bash scripts/ci_klass.sh dokaz OBJECT` в SSH-клоне с origin: rc 0, `dokaz 0e78e748c18f352a981f5cab01697dc47f4e5d73`; в судейской копии без origin та же команда rc 2 `ОТКАЗ: репозиторий API не определён`. Lane l5, содержащий tablo-demo-175, success; отдельную строку CI для ci-gen-083 по имени в registry/ci-steps.tsv не обнаружил, отдельный успех этой клетки не утверждаю.

## Честные контроли

Последовательно, без параллельных батарей: `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` rc 0, 156.8 s, `KLETKI 245 KRASNYH 0`; `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh` rc 0, 16.3 s, published и обе группы клеток ok, все 14 строк STAB caught; `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` rc 0, 3.1 s, clean/dirty/local_fake/missing_harness/missing_harness_local_fake ZELENO; та же `--stabs` rc 0, 9.8 s, семь STAB caught. `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --repo .` rc 0, 0.39 s, все 32 клетки ok. В диффе оракула 175 допущено отсутствие строки бэкенда; присутствующая строка ограничена одной формой из списка либо соответствующей idle-строкой, число idle входит в итог. Отдельная строгость v3 за пределами предмета.

## Мутанты и граничный вход

В одноразовом SSH-клоне OBJECT внутри судейской копии каждый раз менялась только одна операция копирования и затем файл восстанавливался; команды — те же батареи 172 или 185 --repo. Результаты:

| Мутант | rc и наблюдение |
|---|---|
| 172: вместо `(groups / 'subject-groups.json').write_bytes(...)` поставить `pass` | rc 1, `published KRASNO (rc=1)`; остальные сценарии не все красные |
| 185: вместо записи groups поставить `pass` | rc 1, `185 clean KRASNO rc=1`, `GROUP_CONFIG_INVALID`; остальные четыре зелёные |
| 172: записать в `install / 'subject-groups.json'` вместо groups | rc 1, `published KRASNO` |
| 185: записать в `self.harness / 'scripts/subject-groups.json'` | rc 1, `185 clean KRASNO`, `GROUP_CONFIG_INVALID` |
| 172: источник заменить на `subprocess.check_output(['git','-C',str(REPO),'show','HEAD:config/subject-groups.json'])` | rc 0, все клетки зелёные; без расхождения дерева и HEAD байты совпадали |
| 185: аналогично `ROOT` и HEAD | rc 0, все пять клеток зелёные; без расхождения байтов |

ОСТАТОК К-08, ловец architect: зелёный контрпример неверного источника 185 при расхождении источников. В клоне заменить единственное `(ROOT / 'config/subject-groups.json').read_bytes()` на `subprocess.check_output(['git','-C',str(ROOT),'show','HEAD:config/subject-groups.json'])`; изменить в рабочем `config/subject-groups.json` `harness.cap` с 3 на 999; выполнить `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo`. Фактически rc 0: `candidate cap=999, HEAD cap=3`, `185 clean ZELENO rc=0`, остальные четыре ZELENO. Это демонстрация недостаточной привязки проверки, не дефект честного OBJECT: на OBJECT используется `ROOT` рабочей копии. Критерий §Порог и политика 229 не превращают специально внесённую замену в доказанное нарушение кандидата.

Пустой файл, битый JSON `{` и пустой объект `{}` вместо источника, каждый независимо в клоне: 172 rc 1 на `published KRASNO`; 185 rc 1 на `clean KRASNO`, `GROUP_CONFIG_INVALID`, остальные четыре сценария ZELENO. Пустой и битый вход не дал ложного зелёного. Мутация неправильного расположения показывает адресную нейтрализацию: падает положительная клетка, не все клетки. Мутант устаревшего снимка 185 показан сравнением HEAD с изменённым файлом кандидата; 140 отдельно не проверен по указанному отказу среды. Отказ инструментов кодом 127 и отдельная проверка отсутствующего инструмента в PATH не выполнялись; их результаты не утверждаются.

В `НЕ ЗАЩИЩАЕТ` контракта 234 нет строки с ловцом adversary; обязательных строк остатка К-NN для первичной проверки по 192 не найдено. К-09/К-08 228, гонка 142 и mktemp 055 — вне предмета.
