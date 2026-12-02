# Сдача 180 — профильный каталог verdict_sessii

База c2478996f5c7210ba3307e5e31ee75dbdc288d7f, ветка wip/180/architect.
Кандидат — контракт и эта семья; production не изменён. Контроль строится
из Git-снимка базы, не из живых future frozen/refs и не является поставкой production.
Шов: настоящий --osvobodit и следующий --sudit, Mir 140, настоящий resolver/Git.

Для всех команд листа окружение запуска:
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Это штатный шов validate_std, бинарь сверяется по ops/server/validators.tsv;
отсутствие инструмента не считается краснотой предмета.

## Двери

- Честный-контроль · bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --stabs · 0 · 0
- Каталог · bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --catalog · 0 · 0
- Синтаксис · bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --sintaksis · 0 · 0
- Красное-до · bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --repo . · 1 · 1
- Спецификация · bash scripts/check_spec_ready.sh . contracts/180-verdict-sessii-profil.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/180-verdict-sessii-profil.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/180-verdict-sessii-profil.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/180-verdict-sessii-profil.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/180-verdict-sessii-profil.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: последовательные двери выше, check_sdacha --run и pre_critic перед сдачей; done не объявляется · - · -
- К-02 · чисто · вход: V-0081/R-0479, inbox-agent-1802, полный zadanie-vsessii-arch-ready.md и Н-5XB; источник боли атрибутирован как письмо, не собственный census проекта · - · -
- К-03 · чисто · вход: 167 доказательство коммита, 233 оба glob имени, 229 отдельный blok_sredy; D9/D11/208 и риск/изоляция не переписываются · - · -
- К-04 · чисто · вход: дельта только contracts/180-verdict-sessii-profil.md и fixtures/workshop_project/verdict_sessii_profil_180/; общие production-зоны перечислены по git grep · - · -
- К-05 · чисто · вход: инварианты И1–И5 и rc-команды §Приёмочный критерий; после implementer отдельный регресс, не заявленный выполненным сейчас · - · -
- К-06 · чисто · вход: исключения setup/timeout/exec/syntax дают NOT_IMPLEMENTED rc2; нечитаемый профиль проверяется настоящим uid, ошибка инфраструктуры не ловит стаб · - · -
- К-07 · чисто · вход: --model/--stabs реально запускают Bash, Git и profile_resolver; изменённая дверь находится только в удаляемом snapshot/scripts рядом с настоящими зависимостями · - · -
- К-08 · чисто · вход: reference.mutations и --stabs: каждая LINK предъявляется отдельно; перед ней полный честный контроль, у каждого стаба отдельный зелёный сосед · - · -
- К-09 · чисто · вход: профиль отсутствует/валиден/defaults/custom/бит/недоступен, обе формы имён/-vyzov, роли, компонентные приманки, отдельные неподлинности, spend/abort/environment и удалённый коммит · - · -
- К-10 · чисто · вход: полный успешный rc/stdout/stderr, append-only RELEASE по всем полям кроме динамического времени, удаление holder/мьютекса; отказ сохраняет байты ledger/holder · - · -
- К-11 · чисто · вход: ожидания/исходные байты в памяти родителя ДО CLI, содержимое Git-blob берёт настоящий субъект; immutable BASE и hash двери зафиксированы в reference.py · - · -
- К-12 · чисто · вход: JSON json.loads, штатный профильный resolver, Python ast.parse, bash -n, pinned shellcheck; второй парсер профиля/вердикта не написан · - · -
- К-13 · н/п · вход: секретов, токенов, новых variables/environments/сети нет; только локальные fixture-данные и bare-origin · - · -
- К-14 · чисто · вход: каждый запрет имеет честного соседа из reference.mutations; отсутствие профиля зелено, разрешённый custom/defaults путь зелён, env-вердикт с обеими строками зелён · - · -
- К-15 · чисто · вход: --catalog печатает CELLS/STABS/LINKS; census consumers =6 из cat|wc и собственного раскрытия гейта check_spec_ready · - · -
- К-16 · чисто · вход: обычный класс V-0081/R-0479; доверие к Git/PATH/uid и отсутствие исходной истории проекта названы в НЕ ЗАЩИЩАЕТ с ловцами · - · -
- К-17 · н/п · вход: станционный ремонт существующей двери, операций продуктовой модели 188 нет · - · -

## Дельта

Первая авторская сдача нового контракта; предыдущего вердикта этой фазы нет.

## Измеренные предъявления до дверей листа

W --stabs: rc0, 207.42 с; CELLS=53 KRASNYE=0;
STABS=19 LINKS=37 ZHIVYH=0. Все зелёные соседи фактически исполнены.
Контроль не подменяет production: W --repo <своя-копия> дал rc1, 56.20 с,
CELLS=53 KRASNYE=19. Красны ровно проектный источник и его отказные профили:
project-accept, project-impl-fail, project-vyzov, project-critic-sol,
project-reviewer, project-adversary, project-environment, project-round-spent,
project-root-decoy, profile-broken, profile-directory, profile-dangling,
profile-layer-missing, profile-unreadable, project-custom-path,
project-defaults-path, project-alternate-subject, project-environment-round,
project-remote-only. Все station-* и неподлинности — зелёные.

Дословные различающие строки:

```
KRASNO project-accept RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-accept prichina=obryv_bez_verdikta\n' err=b'' expected=verdikt_zakommiten
KRASNO project-environment RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-environment prichina=obryv_bez_verdikta\n' err=b'' expected=blok_sredy
KRASNO project-root-decoy RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-root-decoy prichina=verdikt_zakommiten\n' err=b'' expected=obryv_bez_verdikta
CELLS=53 KRASNYE=19
```

W --catalog rc0: CATALOG CELLS=53 STABS=19 LINKS=37.
Первый --sintaksis без штатного ENV дал rc2 VALIDATOR_MISSING: shellcheck;
установленный pinned бинарь обнаружен по каноническому пути выше, не заменён
другим валидатором. Повтор с явным штатным ENV предъявляется дверью листа.

Начальный контроль выявил ошибки самой новой фикстуры: обязательная
projectLayer.version была пропущена; недоступный профиль законно печатает
пояснение до NOT_IMPLEMENTED; receiver удалённого коммита не нёс пустые
workflow-каталоги. Исправлены входы/ожидания фикстуры, production не подгонялся.
Последующий полный --stabs выше — rc0, без средовых пропусков.

## Граница и рефлексия

Не проверены: production после implementer, регресс соседних батарей после
интеграции, исходная история/живые суды проекта, rollout/done. Нет push,
изменений production/реестров/ролей/docs/owner или обещания выполненного CI.

Процессное наблюдение: в isolated-копии штатный shellcheck установлен вне
HOME дочерней сессии, поэтому --sintaksis без явного штатного шва даёт честный
rc2. Цена — один отказный прогон; закрыто заданием VALIDATE_STD_SHELLCHECK
для дверей, проверка sha256 не ослаблена. Журнал А-NN — только main, здесь
его не дописываем во избежание коллизии общей нумерации.

## Фактические двери сдачи

Все команды исполнялись последовательно в собственной копии, без --sostojanie.
R ниже означает её абсолютный корень; C = contracts/180-verdict-sessii-profil.md.
Таймауты/пороги штатных дверей не менялись.

| Дверь | Команда | rc | Секунды |
|---|---|---|---|
| Спецификация | bash scripts/check_spec_ready.sh R C | 0 | 3.45 |
| Грамматика проводки | bash scripts/check_provodka.sh --grammar R C | 0 | 0.06 |
| Потребители | bash scripts/check_consumers.sh R C | 0 | 1.90 |
| Precision | bash scripts/check_precision_gate.sh R C | 0 | 30.68 |
| Лист с полным выполнением | bash scripts/check_sdacha.sh R C --run | 0 | 475.24 |
| Pre-critic | bash scripts/pre_critic.sh --repo R C | 0 | 688.00 |
| Сухая done-проводка | bash scripts/check_provodka.sh R C | 0 | 0.21 |
| Сухая source-дверь | bash scripts/check_project_sources.sh --repo R --contract C --stage done | 0 | 1.59 |

Дословный итог check_sdacha: «СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)».
Он фактически исполнил полный --model, --stabs, --catalog, --sintaksis и
полный --repo; все заявленные rc совпали. При явном штатном ENV --sintaksis
вернул 0 (не прежний VALIDATOR_MISSING). Pre-critic: «КРИТИК: дверь зелёная».
В нём check_predposylki: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=0;
отдельного замера времени этой внутренней ноги нет. sourceCanon не объявлен:
source-дверь rc0 означает отсутствие канона, не исполнение проектного gate.
