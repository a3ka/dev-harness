FAIL
OBJECT=0d64363cae59ebafa840360becfb795a6387616a
СУД: репо=dev-harness; предмет=235; фаза=контракт; роль=critic; вызов=1 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit235; предыдущий=нет; исключение=нет

## Блок

БЛОКИРУЕТ contracts/235-zakryt-spawn.md:18, contracts/235-zakryt-spawn.md:24, contracts/235-zakryt-spawn.md:61 — К-08: критерий не различает удаление реально существующего резервного пути реестра.
ОБЯЗАТЕЛЬСТВО: при отсутствии профиля стандартный registry допускает fallback `.harness/registry/`; закрытая строка своего репозитория запрещает начало работы, а W --repo . после реализации обязан доказывать инварианты.
СОСТОЯНИЕ: поддерживаемый репозиторий без `harness.project.json`, без `registry/closed-without-done.tsv`, но с `.harness/registry/closed-without-done.tsv`, содержащим `118<TAB>closed by owner`. Исходная операция `predmet_zakryt` в `scripts/zamok_predmeta.sh` строит `zapasnoj="$koren/$KATALOG_SLOYA_PROEKTA/registry/closed-without-done.tsv"`. В отдельном клоне в перенесённой reference-операции она заменена на `zapasnoj="$osnovnoj"`.
НАБЛЮДЕНИЕ: честная reference-дверь на этом входе возвращает rc 1 и полный PREDMET_ZAKRYT; мутант возвращает rc 0 без вывода, разрешая закрытый предмет. При этом полный W --repo . на мутанте возвращает rc 0, `CELLS=117 KRASNYE=0`. Источник входа — явно заявленный fallback контракта и существующий читатель, источник ошибочного механизма — замена его существующей предметной операции, не гипотетический фильтр.
ОБХОД: после такой потери fallback батарея принимает реализацию, которая не читает закрытие своего репозитория и пропускает закрытый номер.
ЗАКРЫВАЮЩЕЕ СВОЙСТВО: различать сохранение резервного чтения и его утрату на поддерживаемом входе; дополнительно сохранить положительный случай удостоверенного отсутствия и приоритет существующего стандартного листа. Способ реализации не предписывается.

## Остальное

СОВЕТ contracts/235-zakryt-spawn.md:42 — полномочный v+1 140 остаётся обязательной предпосылкой до freeze, а не автоматически выданным разрешением; замороженный 140/6 действительно содержит отдельные обещания о замке, arbiter и PROCESS-EKRANY.

Герметичность: у hook-миров перед запуском физически проверяются пути вычисленного state, журнала и event; sessionFile задан `/proc/<pid>/cwd`-алиасом. Мутации выполнялись в клоне со своим `.git`; `GIT_DIR`/`GIT_WORK_TREE` на основной репозиторий не задавались. Это проверка исследованного пути, не утверждение о наблюдении всей файловой системы.

## Карта классов

К-01: чисто — `check_sdacha --run` rc 0, precision rc 0.
К-02: чисто — вход: задание и контекст R-0248/R-0250, четыре сессии и свой реестр.
К-03: чисто — вход: live frozen 140/6; контракт явно требует полномочный v+1 до freeze.
К-04: чисто — `check_precision_gate.sh` rc 0; зоны контракта.
К-05: чисто — вход: раздел приёмочного критерия и команды, живые пробы отдельно после установки.
К-06: чисто — вход: `probe.py` разворачивает ошибки setup/runtime в rc 2.
К-07: чисто — `--stabs` rc 0 включает честный контроль `CELLS=117 KRASNYE=0`.
К-08: блок — потеря резервного пути проходит всю батарею.
К-09: блок — тот же класс: поддерживаемое сочетание отсутствующего профиля и резервного файла не предъявлено.
К-10: чисто — вход: `probe.py`, сравнение полного отказа и снимков до/после.
К-11: чисто — вход: `Cell`, ожидание и before-снимки до вызова двери.
К-12: чисто — вход: существующие resolver и reader в reference, Git и настоящий hook.
К-13: н/п — секреты не предмет.
К-14: чисто — вход: открытые, отсутствующие, пустые и допустимая ссылка в `cells()`.
К-15: чисто — `--stabs` rc 0: 117 клеток, 18 связей; контракт не фиксирует это число как отдельную норму.
К-16: чисто — вход: рисковый класс, модель угроз и расположение установленного hook.
К-17: н/п — станционный предмет без заявленной продуктовой модели 188/sourceCanon.

## Сырые команды и результаты

Везде cwd — собственная копия; TMPDIR внутри неё, VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3. `git switch -C wip/235/critic 0d64363cae59ebafa840360becfb795a6387616a && git rev-parse HEAD`: rc 0, `0d64363cae59ebafa840360becfb795a6387616a`.

`bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run`: rc 0
```
СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)
```
`bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md`: rc 0
```
OK
```

Атака: `git clone -q --no-hardlinks --no-local . <копия>/critic235-attack`; Python импортировал `build.sources` из клона и записал накладку в этот же клон, заменив в `scripts/lib_closed_subject.sh` ровно `zapasnoj="$koren/$KATALOG_SLOYA_PROEKTA/registry/closed-without-done.tsv"` на `zapasnoj="$osnovnoj"` с assert кратности 1. Создание клона/накладки: rc 0, вывод пуст. Второй независимый clone `critic235-honest` получил ту же reference-накладку без замены: rc 0. Для входа создан только `critic235-attack/fallback/.harness/registry/closed-without-done.tsv` с байтами `118\tclosed by owner\n`, без профиля и основного файла.

`bash critic235-honest/scripts/check_closed_subject.sh --repo <копия>/critic235-attack/fallback --subject 118`: rc 1
```
ОТКАЗ: PREDMET_ZAKRYT: 118: closed by owner
```
`bash critic235-attack/scripts/check_closed_subject.sh --repo <копия>/critic235-attack/fallback --subject 118`: rc 0, stdout/stderr пусты.

`bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` из `critic235-attack`: rc 0; `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs` из собственной копии: rc 0. Первые 118 строк сырого вывода обеих команд побайтно совпали (ниже); только `--stabs` напечатал дополнительно строки LINK и MUTANTS, приведённые следом.
```
CELL check-station-closed rc=0
CELL check-station-open rc=0
CELL check-station-absent rc=0
CELL check-station-empty rc=0
CELL check-station-no-lf rc=0
CELL check-station-dangling rc=0
CELL check-station-directory rc=0
CELL check-station-escape rc=0
CELL check-station-unreadable rc=0
CELL check-station-parent-link rc=0
CELL check-station-prefix rc=0
CELL check-station-other-field rc=0
CELL check-station-inside-link rc=0
CELL check-project-closed rc=0
CELL check-project-open rc=0
CELL check-project-absent rc=0
CELL check-project-empty rc=0
CELL check-project-no-lf rc=0
CELL check-project-dangling rc=0
CELL check-project-directory rc=0
CELL check-project-escape rc=0
CELL check-project-unreadable rc=0
CELL check-project-parent-link rc=0
CELL check-project-prefix rc=0
CELL check-project-other-field rc=0
CELL check-project-inside-link rc=0
CELL check-custom-closed rc=0
CELL check-custom-open rc=0
CELL check-custom-absent rc=0
CELL check-custom-empty rc=0
CELL check-custom-no-lf rc=0
CELL check-custom-dangling rc=0
CELL check-custom-directory rc=0
CELL check-custom-escape rc=0
CELL check-custom-unreadable rc=0
CELL check-custom-parent-link rc=0
CELL check-custom-prefix rc=0
CELL check-custom-other-field rc=0
CELL check-custom-inside-link rc=0
CELL check-alternate-values rc=0
CELL check-profile-broken rc=0
CELL hook-station-architect-closed rc=0
CELL sudit-station-architect-closed rc=0
CELL hook-station-architect-open rc=0
CELL sudit-station-architect-open rc=0
CELL hook-station-implementer-closed rc=0
CELL sudit-station-implementer-closed rc=0
CELL hook-station-implementer-open rc=0
CELL sudit-station-implementer-open rc=0
CELL hook-station-critic-closed rc=0
CELL sudit-station-critic-closed rc=0
CELL hook-station-critic-open rc=0
CELL sudit-station-critic-open rc=0
CELL hook-station-adversary-closed rc=0
CELL sudit-station-adversary-closed rc=0
CELL hook-station-adversary-open rc=0
CELL sudit-station-adversary-open rc=0
CELL hook-station-reviewer-closed rc=0
CELL sudit-station-reviewer-closed rc=0
CELL hook-station-reviewer-open rc=0
CELL sudit-station-reviewer-open rc=0
CELL hook-station-arbiter-closed rc=0
CELL sudit-station-arbiter-closed rc=0
CELL hook-station-arbiter-open rc=0
CELL sudit-station-arbiter-open rc=0
CELL hook-station-batch-0 rc=0
CELL hook-station-batch-1 rc=0
CELL hook-station-batch-2 rc=0
CELL hook-station-override rc=0
CELL hook-station-unreadable rc=0
CELL make-station-closed rc=0
CELL spawn-station-closed rc=0
CELL prepare-station-closed rc=0
CELL pin-station-closed rc=0
CELL pin-station-stale rc=0
CELL pin-station-open rc=0
CELL hook-project-architect-closed rc=0
CELL sudit-project-architect-closed rc=0
CELL hook-project-architect-open rc=0
CELL sudit-project-architect-open rc=0
CELL hook-project-implementer-closed rc=0
CELL sudit-project-implementer-closed rc=0
CELL hook-project-implementer-open rc=0
CELL sudit-project-implementer-open rc=0
CELL hook-project-critic-closed rc=0
CELL sudit-project-critic-closed rc=0
CELL hook-project-critic-open rc=0
CELL sudit-project-critic-open rc=0
CELL hook-project-adversary-closed rc=0
CELL sudit-project-adversary-closed rc=0
CELL hook-project-adversary-open rc=0
CELL sudit-project-adversary-open rc=0
CELL hook-project-reviewer-closed rc=0
CELL sudit-project-reviewer-closed rc=0
CELL hook-project-reviewer-open rc=0
CELL sudit-project-reviewer-open rc=0
CELL hook-project-arbiter-closed rc=0
CELL sudit-project-arbiter-closed rc=0
CELL hook-project-arbiter-open rc=0
CELL sudit-project-arbiter-open rc=0
CELL hook-project-batch-0 rc=0
CELL hook-project-batch-1 rc=0
CELL hook-project-batch-2 rc=0
CELL hook-project-override rc=0
CELL hook-project-unreadable rc=0
CELL make-project-closed rc=0
CELL spawn-project-closed rc=0
CELL prepare-project-closed rc=0
CELL pin-project-closed rc=0
CELL pin-project-stale rc=0
CELL pin-project-open rc=0
CELL project-pack-spawn-open rc=0
CELL hook-project-process-closed rc=0
CELL hook-project-process-open rc=0
CELL spawn-auto-station-closed rc=0
CELL spawn-auto-project-closed rc=0
CELL spawn-auto-station-open rc=0
CELLS=117 KRASNYE=0
```
Дополнительный сырой вывод `--stabs`:
```
LINK architect-only hook-project-critic-closed rc=1
LINK station-only check-project-closed rc=1
LINK missing-is-error check-project-absent rc=1
LINK unreadable-is-open check-station-unreadable rc=1
LINK no-reason check-station-closed rc=1
LINK hook-bypass hook-station-architect-closed rc=1
LINK hook-first-only hook-project-batch-2 rc=1
LINK make-bypass make-project-closed rc=1
LINK spawn-bypass spawn-station-closed rc=1
LINK auto-bypass spawn-auto-station-closed rc=1
LINK prepare-bypass prepare-project-closed rc=1
LINK arbiter-bypass sudit-station-arbiter-closed rc=1
LINK pin-bypass pin-project-closed rc=1
LINK stale-pin-bypass pin-project-stale rc=1
LINK write-before-denial hook-project-architect-closed rc=1
LINK override-bypass hook-station-override rc=1
LINK special-bypass hook-project-process-closed rc=1
LINK prefix-match check-station-prefix rc=1
MUTANTS=18 LINKS=18 ZHIVYH=0
```
