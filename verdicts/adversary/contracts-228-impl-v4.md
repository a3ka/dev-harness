accept
OBJECT=62b480d54dae7c1d74dd3afab886f6ef8237f70c
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=adversary; вызов=4 (узкий; слово владельца R-0240 п.2 + R-0242; SANKCIJA 14:11:05Z); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv228d; предыдущий=verdicts/adversary/contracts-228-impl-v3.md

## Область и независимость

Только исполнение арбитража К-08, дельта R-0242, зависимый регресс и CI. Кандидат неизменён. Авторы трёх коммитов — architect, architect, implementer (`git log --format='%h %an %s' ccf5a7df2..62b480d54`, rc 0); судья не автор. Фактическую модель и порядок подписей проверяет оркестратор. SourceCanon не объявлен, архитектура 188 неприменима. Мутации и миры имеют собственные .git. WORKTREE — только адрес доставки.

`W=bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`; окружение: TMPDIR внутри копии `tmp/adv228d`, VALIDATE_STD_PYTHON=/usr/bin/python3, VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck.

## Позитивные контроли и инъекции

```
W --repo .       rc=0 KLETKI=153 ZELENYE=153 KRASNYE=0
W --model        rc=0 KLETKI=153 ZELENYE=153 KRASNYE=0
HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0
W --stabs        rc=0 STABS=59 BINDINGS=137 ZHIVYH=0
W --catalog      rc=0 CELLS=153 STABS=59 BINDINGS=137 ROWS=148 MATRIX=586
W --parsing      rc=0 БАТАРЕЯ owner228: итог 4/4 классов закрыто
W --sintaksis    rc=0 SYNTAX rc=0
```
`KRASNO snapshot` — намеренный отрицательный контроль снимка, не красная клетка. Честные linear-sanctioned-carrier, merge-sanctioned-carrier, merge-branch-only-carrier, authority-self-permit-merge зелёны: клетки проверяют оба режима и точные диагностики. Самоамнистия не работает.

В `W --repo .` инъекции в точный argv `git -C <world> log --format=%H -s --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv`, по одному попаданию на режим, прочие операции исполняет настоящий Git:
```
carrier-log-rc-1     git rc=1   stdout='' CLI [1,1] FAIL перечисление коммитов носителя не читается (git log rc=1)
carrier-log-rc-127   git rc=127 stdout='' CLI [1,1] FAIL перечисление коммитов носителя не читается (git log rc=127)
carrier-log-junk     git rc=0   stdout='not-a-sha-line\n' CLI [1,1] FAIL неверный коммит git log носителя
carrier-log-crlf     git rc=0   stdout='a'*40+'\r\n' CLI [1,1] FAIL неверный коммит git log носителя
carrier-log-nonhex   git rc=0   stdout='ABCDEF0123456789ABCDEF0123456789ABCDEF01\n' CLI [1,1] FAIL неверный коммит git log носителя
```
В паре сначала обычный режим, затем --oracle. Перед входом настоящий список `[merge, side]`; проверены HEAD/байты реестра и отсутствие чтения мусора как тела коммита.

## Мутации

`python3 fixtures/workshop_project/owner_overrides_228/production_mutations.py` без `--reference`, rc 0. Пять отдельных клонов и пять полных W --repo; `-s` нормализуется к эквивалентному `--no-patch` в клоне для якорей стабов. Захват `|| owner_log_rc=$?` сохраняется. Сырые итоги:
```
PRODUCTION_MUTATION=carrier-log-rc-off ANCHORS=1 RAW_RC=1 RED=['carrier-log-rc-1', 'carrier-log-rc-127'] MATCH=1; KLETKI=153 ZELENYE=151 KRASNYE=2
PRODUCTION_MUTATION=carrier-log-sha-off ANCHORS=1 RAW_RC=1 RED=['carrier-log-junk', 'carrier-log-crlf', 'carrier-log-nonhex'] MATCH=1; KLETKI=153 ZELENYE=150 KRASNYE=3
PRODUCTION_MUTATION=carrier-first-parent-filter-off ANCHORS=1 RAW_RC=1 RED=['merge-second-parent-only', 'merge-second-parent-only-oracle'] MATCH=1; KLETKI=153 ZELENYE=151 KRASNYE=2
PRODUCTION_MUTATION=carrier-first-parent-filter-all-merges ANCHORS=1 RAW_RC=1 RED=['merge-branch-only-carrier', 'authority-self-permit-merge'] MATCH=1; KLETKI=153 ZELENYE=151 KRASNYE=2
PRODUCTION_MUTATION=carrier-first-parent-history-only ANCHORS=1 RAW_RC=1 RED=['merge-branch-only-carrier', 'merge-second-parent-only-side-denied', 'merge-second-parent-only-side-denied-oracle', 'authority-self-permit-merge'] MATCH=1; KLETKI=153 ZELENYE=149 KRASNYE=4
```
Итого 5 пойманных/0 прошедших production-мутантов. Отдельно `W --stabs` предъявил все десять назначенных связей этих пяти стабов с именами клеток: 10 POIMAN; 137/137 связей всей батареи пойманы. На SHA-мутанте диагноз меняется и прочитано тело мусора, а не доказан допуск; не называем это обходом. Соседние честные разрешённые linear/merge не краснеют при этих атаках.

## R-0242

На clone --no-hardlinks с тегами, `git log --format=%H -s --no-renames --diff-merges=first-parent ustav/1..ccf5a7df2 -- registry/owner-overrides.tsv` rc 0:
```
349d358c8f139acdf8c6013cd385b6e8d3143eb8
9f2a04261fac19cdda1d7c7b8ee3e487384f9529
2e8a537dbbf153e5e820eca86ffa1d5e4172e977
```
`git diff --quiet 349d358c8^1 349d358c8 -- registry/owner-overrides.tsv` rc 0. После условия по каждому merge через `git show -s --format=%P` и этот diff остались 9f2a04261fac19cdda1d7c7b8ee3e487384f9529 и 2e8a537dbbf153e5e820eca86ffa1d5e4172e977; команда фильтра rc 0. История перечисляется целиком, не только first-parent.

Реальные миры из W: merge-second-parent-only, merge b1e079b75d646679500fd82f71148c2f20d3875e, diff ^1 rc 0, ^2 rc 1, CLI [0,0]; merge-second-parent-only-side-denied, merge 717b3ca0a4af4fb2b8d69bc7b853210140706f38, side 2c8a38109106f92464a575f97fbf1002a4eff067, диффы [0,1], CLI [1,1], точный FAIL на `2c8a3810`, не SHA merge.

Дополнительный реальный merge-мир: side санкционированно вводит TSV, merge без санкции. При точечной инъекции только `git -C <world> diff --quiet <merge>^1 <merge> -- registry/owner-overrides.tsv` rc 2, остальные команды настоящие; нормальный и --oracle: rc 1, stdout пуст, `FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в a4710fa9`. Трасса по одному точному попаданию в каждом режиме. Команда `python3 tmp/adv228d/diff_probe.py`, rc 0. Отказ сравнения не приравнен к пустой дельте.

## Регресс

```
bash fixtures/workshop_project/okno_zamorozki_200/red_okno_zamorozki_200.sh --repo .            rc=0 клеток 11, красных 0, зелёных 11
bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh --repo .          rc=0 KLETKI=50 ZELENYE=50 KRASNYE=0
bash fixtures/workshop_project/incr_pustoe_okno_217/red_incr_pustoe_okno_217.sh --repo .        rc=0 KLETKI=41 ZELENYE=41 KRASNYE=0
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo . rc=0 KLETKI=342 ZELENYE=342 KRASNYE=0
```
`bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` на OBJECT rc 1, `KLETKI=71 ZELENYE=8 KRASNYE=63`; в отдельном clone на 3b2e5c0ec та же команда rc 1 с теми же 63 именами и статусами. Это предсуществующее красное, не представлено как зелёный регресс или вина данной дельты.

## Остатки

ОСТАТОК: К-01 — не укусил: точечная инъекция отказа Git — средство измерения операционной ошибки, не утверждение о допустимой компрометации PATH. `W --repo .` rc 0, carrier-log-rc-1/-127 зелены.
ОСТАТОК: К-02 — не укусил: `W --repo .` rc 0, честные разрешённые linear/merge зелены; семантика решения владельца вне механического суда.
ОСТАТОК: К-03 — не укусил: `W --catalog` rc 0, CELLS=153 STABS=59 BINDINGS=137.
ОСТАТОК: К-04 — не укусил: `W --model` rc 0, REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0; не объявляем полный живой пересъём исторического паритета.

## CI и подпись

`registry/ci-steps.tsv:343` содержит для 228 все шесть режимов, lane l6 в `.github/workflows/ci.yml:282`; `check:charter` в legkij. Полный CI здесь не запускался; ранее известные причины красного CI не объявлены успешными. Предкоммитный `bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <этот-абсолютный-путь>` rc 0, `VERDICT_BRANCH=wip/228/adversary`. После коммита вывод передаётся отдельно.
