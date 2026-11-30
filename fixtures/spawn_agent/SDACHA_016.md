# СДАЧА 016/v5 — исправление Блока 1 Crit016v5

Вход исправления: 099f4a54ea97b2ab45fecfc415d7dcce6eaa8293; вердикт Crit016v5, вызов 1/2, OBJECT того же SHA. Сравнение обязательств — frozen/contracts/016/4. Обещание пачки: различающая приёмка явного recovery отсутствующего зарегистрированного worktree с сохранённой веткой. Production, И-1…И-9, зоны, CI и реестры не меняются. Реализация recovery остаётся implementer 234 после ленда 231/228; зелёный контроль reference не объявлен готовностью production.

## Двери

- механизм-hooks · bash scripts/check_hooks.sh . · 0 · 0
- пре-критик · bash scripts/pre_critic.sh --repo . contracts/016-izoljacija-agenta.md · 0 · 0
- спецификация · bash scripts/check_spec_ready.sh . contracts/016-izoljacija-agenta.md · 0 · 0
- пересечения · bash scripts/check_precision_gate.sh . contracts/016-izoljacija-agenta.md · 0 · 0
- модель-угроз · bash scripts/check_threat_model.sh . contracts/016-izoljacija-agenta.md · 0 · 0
- предпосылки · bash scripts/check_predposylki.sh . contracts/016-izoljacija-agenta.md · 0 · 0
- грамматика-проводки · bash scripts/check_provodka.sh --grammar . contracts/016-izoljacija-agenta.md · 0 · 0
- потолки · bash scripts/check_ceilings.sh . · 0 · 0

Итог после исправления грамматики строк листа: `bash scripts/check_sdacha.sh . contracts/016-izoljacija-agenta.md --run` → rc=0, `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=4)`. Все восемь команд раздела исполнены этой дверью; расхождений заявленного и фактического rc нет.

## Карта классов

- К-01 · чисто · вход: команды дверей выше; SDACHA_OKRUG разрывает рекурсию листа · - · -
- К-02 · чисто · вход: frozen 016/4, §Совместимость 234 с origin/wip/234/architect, дельта 016/v5; пакет и dual-control сохранены · - · -
- К-03 · чисто · вход: прежние И-1…И-9, зоны и обычный запрет повторного spawn не изменены · - · -
- К-04 · чисто · вход: новые probe/entrypoint и лист только в fixtures/spawn_agent/; контракт отдельным коммитом · - · -
- К-05 · чисто · вход: bash fixtures/spawn_agent/red_recovery_016.sh --repo . — действительный пакет, реальный spawn, tip != main, физическая утрата зарегистрированного checkout, явный recovery · - · -
- К-06 · чисто · вход: recovery_016.py — сбои подготовки/timeout дают rc 2, расхождение наблюдения — rc 1; вечно-красное не объявляется контролем · - · -
- К-07 · чисто · вход: настоящие make_task/spawn/Git/profile_resolver; World 161 используется без двойника дверей · - · -
- К-08 · чисто · вход: исполняемые мутации проверены в частной reference-установке; сырые результаты ниже; production отказ без recovery даёт rc 1 · - · -
- К-09 · чисто · вход: probe принимает документированные argv; отрицательные входы — живой worktree, двойной spawn, отсутствующий пакет и отсутствие авторитетного тега · - · -
- К-10 · чисто · вход: память хранит tip, main, reflog, байты пакета/агентского файла и регистрацию; stdout сверяется с собственной веткой и реальным checkout/HEAD · - · -
- К-11 · чисто · вход: Git-отношения и байты после вызова; fake WORKTREE/BRANCH без своего checkout не засчитывается · - · -
- К-12 · чисто · вход: точный stdout-контракт из 016, Git plumbing, bash -n, pinned shellcheck, Python compile; нового формата не введено · - · -
- К-13 · н/п · новых secrets/variables/environments и секретного вывода нет · - · -
- К-14 · чисто · вход: честный reference и эквивалентная запись printf зелены; отрицательные сценарии исполняются каждый своим входом и повтором · - · -
- К-15 · чисто · вход: число дверей/карты/дельты считает check_sdacha; census 6 сохранён последней строкой контракта · - · -
- К-16 · чисто · вход: только оформление различения уже обещанного recovery; обычный spawn и recovery живого worktree остаются отказами · - · -
- К-17 · н/п · станционный предмет, продуктовая модель 188 не объявлена · - · -

## Дельта

Блок 1 (К-05/07/08/10) закрывается способом «клетка»: отдельная обязательная rc-команда в приёмке 016 вместо неразличающего существующего scope. От снятия/границы отказано: это ослабило бы уже обещанное восстановление; готового канона результата recovery нет. Используются существующий World 161 и настоящие инструменты. Оракул 234 не переизобретается для переноса state: новая клетка не фиксирует базу размещения. Нужен собственный оракул именно recovery: батареи 234 нет в OBJECT; её state-recover прекращает проверку при несовпадении размещения ещё до recovery, не создаёт tip != main и не сверяет stdout восстановительного вызова. Поэтому простая ссылка на неё не различает все наблюдения Блока 1 на входном дереве. Чужая батарея не изменена.

- К-05 · клетка · bash fixtures/spawn_agent/red_recovery_016.sh --repo . · 1 · 1
- К-07 · канон/инструмент · bash fixtures/spawn_agent/red_recovery_016.sh --repo . · 1 · 1
- К-08 · клетка · bash fixtures/spawn_agent/red_recovery_016.sh --repo . · 1 · 1
- К-10 · клетка · bash fixtures/spawn_agent/red_recovery_016.sh --repo . · 1 · 1

### Сырой замер production до реализации

Команда: `bash fixtures/spawn_agent/red_recovery_016.sh --repo .`, rc **1** на входном 099f4a54ea97b2ab45fecfc415d7dcce6eaa8293 с добавленной клеткой (production не менялся):

```
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=f2e3bd96bff48a823977eb93878a0b682ff478e2 main=2e5ab6a955d97da2f11250068e8fc7b2a1095082
RED_RECOVERY_016: RECOVERY: rc=1, expected=0; spawn_agent: неизвестный аргумент: --recover-missing
использование: spawn_agent.sh --author <имя> [--nnn <номер>] [--root <каталог>]
```

Далее штатный usage перечислил --author/--nnn/--root и stdout-контракт. Числа 0/1 здесь — из реального вывода, не из вердикта. Отдельный прежний scope не прогонялся повторно: его rc=0 на том же OBJECT уже установлен критиком и не оспаривается.

### Честный контроль и контрпримеры

Для проверки самой клетки `build.installation(..., model=True)` из опубликованного 234 применён только к частной копии scripts/config. Команда клетки та же, `--repo` указывал эту копию. Связи мутаций исполнялись Python-драйвером в удаляемом tmp; в текст контракта не переносились. Это проверка оракула, НЕ подмена живого `--repo .` reference-накладкой. Сырые итоги драйвера:

```
honest rc=0 expected=0
no-recovery rc=1 expected=1
RED_RECOVERY_016: RECOVERY: rc=1, expected=0; ОТКАЗ: git branch wip/761/architect отказал
reset-main rc=1 expected=1
RED_RECOVERY_016: RECOVERY: HEAD != saved tip
lying-stdout rc=1 expected=1
RED_RECOVERY_016: RECOVERY: WORKTREE/BRANCH stdout
live-green rc=1 expected=1
RED_RECOVERY_016: LIVE_RECOVERY[1]: expected rc=1 RECOVERY_LIVE; rc=0
missing-packet-green rc=1 expected=1
RED_RECOVERY_016: MISSING_PACKET[1]: rc=0
no-dual-control rc=1 expected=1
RED_RECOVERY_016: DUAL_CONTROL[1]: expected rc=1 не выдан авторитетом; rc=0
equivalent-printf rc=0 expected=0
```

Честный и эквивалентный контроль каждый напечатал `RECOVERY rc=0` и `RECOVERY_AFTER_REFUSALS rc=0` с тем же HEAD=tip, а также DOUBLE_SPAWN[1]/[2], LIVE_RECOVERY[1]/[2], MISSING_PACKET[1]/[2], DUAL_CONTROL[1]/[2] — каждый rc=1 с собственной причиной. Эквивалентная запись — два отдельных printf вместо одного для двух строк stdout. Полный драйвер завершился rc=0. Предварительный честный прогон выявил ошибку самой клетки: регистрацию после recovery сравнивали с состоянием до него; исправлено снятием ожидания непосредственно до отрицательного вызова, после чего честный контроль rc=0. Новых обязательств об уборке stale-регистраций этим не вводится.

### Вывод формы в этой копии

`SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/016-izoljacija-agenta.md`, rc=0:

```
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=1
  ok   гейт трека:
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
```

Слова «красна» в трёх строках — дословные подписи штатной двери, итог rc=0.

`bash scripts/check_spec_ready.sh . contracts/016-izoljacija-agenta.md`, rc=0:

```
спек-гейт 036: В4 — семья staged в правке этим же черновиком — В4 для неё судит критик
спек-гейт 036: В4 — семья hooks в правке этим же черновиком — В4 для неё судит критик
спек-гейт 036: В4 — семья contract_frozen в правке этим же черновиком — В4 для неё судит критик
OK
```

bash -n, shellcheck 0.11.0 entrypoint и Python py_compile helper — rc=0. Установка shellcheck: VALIDATE_STD_SHELLCHECK из задания; TMPDIR дверей — /tmp/dev-harness-verify. Полная батарея 234, реализация production, CI, staged/land/GC и freeze/done не проверялись этой исправительной пачкой.

## Рефлексия процесса

Прежний лист называл К-05/07/10 чистыми по форме, хотя новое обещание не имело различающей команды: контроль hooks не свидетельствует recovery. Исправление — обязательная поведенческая клетка, не новый абзац оправдания. Общий А-журнал в wip не меняется; наблюдение для записи в main передаётся оркестратору. Ошибка pre-call-снимка в собственной клетке поймана честным reference до сдачи; замер до её ремонта не предъявляется зелёным. Находок вне задания нет.
