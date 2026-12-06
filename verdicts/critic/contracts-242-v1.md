accept
OBJECT=71aab705c3904b258efa87106ecde63fd6f1f43e
СУД: repo=dev-harness; предмет=242; фаза=контракт v1; роль=critic; вызов=1; сессия=Critic242; модель-план=config/agent_models.json; SHA=71aab705c3904b258efa87106ecde63fd6f1f43e

Модель окружения судьи `openai-codex/gpt-6.1-terra`; конфиг OBJECT: `critic → apex-sol → @gpt-terra`, autoFallback=false. Автор коммита — architect, судья — Critic242. Задание сообщает первый вызов из 2. Доступный HANDOFF из OBJECT и delivery-WT не содержит установленной строки этого вызова; фактический trace автора и допись строки СУД после старта здесь не подтверждены. До материализации оркестратор обязан сверить свой живой учёт, trace и независимость; этот файл сам по себе их не удостоверяет.

Контракт судился на HEAD указанного OBJECT. R-0589 и замена именно Р2/Р4 указаны в contracts/242-sh7-a-check-staged-vetka.md:12,37–46; жёсткие main/detached/non-wip, зона и mint сохранены в И1–И5, :58–66. Frozen 018/1 и done 241/1 существуют; контекстные замороженные зоны проверены дверью context в сдаточном листе. Старая копия 080 s9 не меняется: её тестовая identity не имеет замороженной зоны, см. SDACHA.md «Замена прежних клеток» и stub_s9.sh:201–214. Модель не объявляет изменение капа C.

## Проверки

Рабочая копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Critic242`, ветка `wip/242/critic`; setup `bash scripts/pre_judge.sh setup --repo "$PWD" --object 71aab705c3904b258efa87106ecde63fd6f1f43e --subject 242 --role critic` rc0. Сдаточный лист выполнен первым, асинхронно, с `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800` и pinned `VALIDATE_STD_SHELLCHECK`: `bash scripts/check_sdacha.sh "$PWD" contracts/242-sh7-a-check-staged-vetka.md --run` rc0, сырой итог `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`; совпадает с заявлением SDACHA.

B=`bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh`, TMPDIR=копия/tmp/j:

```
B --repo .       rc=1  KLETKI 33 KRASNYH 15
B --model        rc=0  KLETKI 33 KRASNYH 0
B --stabs        rc=0  STABY 13 ZHIVYH 0
B --catalog      rc=0  KLETKI 33 STABY 13
B --sintaksis    rc=0
check_precision_gate.sh "$PWD" contracts/242-sh7-a-check-staged-vetka.md  rc=0  OK
check_provodka.sh . contracts/242-sh7-a-check-staged-vetka.md              rc=0
```

Все 13 стабов напечатали `NAMED_RED True HONEST_NEIGHBOR True`, в том числе main-warns, detached-warns, warning-no-record, silent-success, all-guard-removed, zone-lowered, branch-error-open и branch-error-output-trusted. Производственные 15 RED — предметные, в том числе foreign, similar и branch-error-output, не runtime. Пустая identity и control-own/control-foreign исполнены в обеих батареях. `git log` и `git rev-parse frozen/contracts/018/1^{commit} frozen/contracts/241/1^{commit} done/contracts/241/1^{commit}` rc0; поиск `check_staged.sh` по contracts и код gitw_preflight_071, zamok_predmeta и land_agent сверены. Не утверждается проверка фактического журнала GitHub CI вне пробника.

## Собственные атаки

`python3 -B "$PWD/tmp/j/critic_mutations.py"` rc0: три одноразовых клона со своими .git от OBJECT, честная модель BASE и отдельно изменённый scripts/check_staged.sh, затем B --repo на каждом. Сырые строки:

```
only-suffix-warning: RC 1; RED foreign rc=1 expected=0 EFFECT=True; KLETKI 33 KRASNYH 10
only-nested-warning: RC 1; RED foreign rc=1 expected=0 EFFECT=True; KLETKI 33 KRASNYH 12
foreign-bypasses-zone: RC 1; RED foreign-outside rc=0 expected=1 EFFECT=True; KLETKI 33 KRASNYH 3
MUTATIONS_RC=0
```

Первые две меняли модельное `wip/*)` соответственно на `wip/*-*)` и `wip/*/*/*)`. Третья заменила существующий вызов `zones_match_path` в главном цикле условием, пропускающим его на `wip/018/architect`. Батарея поймала все три; она сравнивает и трубы, поэтому в третьей атаке разрешённая клетка также красная из-за пропавшей строки зон. Результаты не выдаются за проверку реализации, которой ещё нет.

`python3 -B "$PWD/tmp/j/critic_attack.py"` rc0: настоящий Git-мир с собственным .git, staged в зоне, закреплённый BASE и модель; в отдельном клоне создана более поздняя версия frozen/contracts/001/2 с теми же зонами и чужая frozen/contracts/777/1, теги получены в окружающие refs мира; код, HEAD и staged не менялись. До и после непосредственно запускался реальный CLI. Сырой итог для обеих труб и rc: `FUTURE foreign BEFORE (0, …) AFTER (0, …) SAME True`; `FUTURE own BEFORE (0, …) AFTER (0, …) SAME True`; `FUTURE_RC=0`. Это сравнение полных байтовых троек; отдельный контроль эффекта до/после каждого вызова этой атаки не снимался, соответствующий контроль эффекта есть в 33 клетках батареи (`EFFECT=True`). Равенство creatordate здесь отдельно не проверялось; источник зон использует локальные высшие версии, а не датированный снимок 223.

## Карта классов

К-01: чисто — check_sdacha --run, precision, проводка и синтаксис rc0.
К-02: чисто — R-0589 и contracts/242:12,18,58–66; 241 done-тег прочитан Git.
К-03: чисто — contracts/242:37–46, frozen 018/1 и замена Р2/Р4, сохраняя Р1/Р3.
К-04: чисто — contracts/242:90–98, context в check_sdacha rc0, зоны implementer/orchestrator.
К-05: чисто — contracts/242:76–88 связывает инварианты с rc-командами.
К-06: чисто — probe.py:183–185, 218–221, 294–300: runtime не классифицируется предметной краснотой.
К-07: чисто — --model rc0, независимая атака будущими тегами: обе полные тройки неизменны.
К-08: чисто — --stabs 13/13 и три собственные мутации rc1 на --repo.
К-09: чисто — каталог 33: own/foreign/suffix/nested, outside, ошибки ветки, identity и mint.
К-10: чисто — probe.py:176–180,188–221 сравнивает rc, обе полные трубы и состояние мира.
К-11: чисто — probe.py:191–209 снимает ожидание до запуска кандидата, BASE закреплён.
К-12: чисто — probe.py использует настоящий Git и baseline CLI, syntax зовёт validate_std.
К-13: н/п — новых секретов, credential или публичного экспорта секретов нет.
К-14: чисто — --stabs: 13 HONEST_NEIGHBOR True, собственные own-контроли.
К-15: чисто — каталог 33/13 и --repo 33/15 совпадают с SDACHA.
К-16: чисто — contracts/242:5,112–121: рисковый класс, граница угроз и ловцы названы.
К-17: н/п — станционный Git-guard, продуктовая архитектурная модель не объявлена.
