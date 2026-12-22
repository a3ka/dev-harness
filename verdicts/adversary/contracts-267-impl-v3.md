FAIL
OBJECT=956e34ccdc9484d503dbcb4f06d08907137c5044
СУД: repo=dev-harness; предмет=267; фаза=реализация; роль=adversary; вызов=3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv267c; SHA=956e34ccdc9484d503dbcb4f06d08907137c5044; предыдущий=wip/267/adversary 79632ab9a

Повтор по дельте §246, вне счёта. Собственная копия `tmp/adv267-copy`, ветка `wip/267/adversary`; setup rc0. sourceCanon не объявлен. Б-01 и Б-02 Rev267a прочитаны. `bash scripts/models_actual.sh --tsv --bind --session Adv267c` rc0, полный вывод:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv267c	956e34ccdc9484d503dbcb4f06d08907137c5044
adversary	openai-codex/gpt-6.1-terra	allowed	Adv267c	956e34ccdc9484d503dbcb4f06d08907137c5044
```

## К-03 БЛОКИРУЕТ — не выполнено обязательство переиспользования индекса 113

ПРОИСХОЖДЕНИЕ: дельта исправления Б-01. КЛАСС: К-03, обязательство не выполнено. Замороженный контракт `contracts/267-incr-okno-merge-base.md:31`, Frontier: «Production переиспользует индекс 113, не делает новый log на каждую пару». Новая реализация вместо переиспользования индекса выполняет отдельный полный `g log … "$INCR_BASE"` в `scripts/check_charter.sh:1357-1359`, разбирает его в отдельный `__cert_doc_commits`; затем самостоятельно строит индекс 113 вызовом `g log … HEAD` в `:1600-1602`. Это не log на каждую пару, но и не использование индекса 113; оба выраженных требования действуют одновременно. При чужом кеше выполняются оба обхода одной достижимой истории. Класс не сводится к недоказанному порогу секунд.

Воспроизведение: `bash /tmp/dev-harness-verify/orch/rev267-repro/repro_merge_cert.sh "$PWD" "$PWD/tmp/j/repro"`; затем из `tmp/j/repro`, не меняя кеш: `GIT_TRACE="$PWD/../git-trace-world" bash ../../../scripts/check_charter.sh --incr "$PWD/../repro.cache" "$PWD"` → rc1 (ожидаемый FAIL в land-merge). В trace два раздельных вызова:
```
git log -z '--format=%x00%H' --name-only --no-renames --diff-filter=MD --diff-merges=first-parent a123cae2e569c3dcaa994d3dc88bdc34173e37f2
git log -z '--format=%x00%H' --name-only --no-renames --diff-filter=MD --diff-merges=first-parent HEAD
```
Первый SHA — B, второй — H, общая история реальна, не подставной git. Закрывающее свойство: сертификат использует уже построенное перечисление/индекс 113, сохраняя различение доступности из B и S и fail-closed. Зелёная батарея ниже этого обязательства не обнаружила. Числа времени/вызовов по чужому кешу в замороженном тексте не заданы как порог «не хуже full»: скорость — остаток, отдельно измеренный автором, но не второй блок по произвольному порогу.

## Б-01 и Б-02: адресный повтор

`repro_merge_cert.sh "$PWD" "$PWD/tmp/j/repro"` → внешний скрипт rc0: oracle rc1 и foreign rc1, оба выдали один FAIL для `plans/001-p.md` в land-merge `4c6ae862`; чужой кеш `cc55bb7d` не изменён; AGENTS/ROADMAP сужены до B, нарушенный план дал FAIL вместо ложной ok-строки. Скрипт напечатал и пустой pathspec-log старого сертификата. Б-01 в этом воспроизведении закрыт.

Свои registry-миры `bash tmp/j/lane-probe.sh` → rc0 самого пробника: nested `timeout --verbose 0.2s sleep 4` и `exit 124` при лимите 5 дали rc124 без LEGKIJ_TIMEOUT; `sleep 8` при лимите 1 дал rc124 и `LEGKIJ_TIMEOUT real (1s)`; игнорирующий TERM процесс дал TERM, KILL, rc124 и `LEGKIJ_TIMEOUT kill (1s)` за 3 секунды; собственный `exit 137` дал rc137. Вложенная фальшивая строка TERM в stderr с exit124 не дала LEGKIJ_TIMEOUT. Поздний ключ не исполнился. Б-02 в этих проверках закрыт.

`python3 tmp/j/topology-probes.py` и `python3 tmp/j/conflict-probes.py` → rc0: независимые модификации reviewer-world — octopus, смена режима, удаление и возврат, конфликтный merge `-X ours`, evil merge с ручной заменой содержимого — дали совпадающие oracle/foreign rc1 и FAIL (1, 2, 2, 1, 1 соответственно), чужой кеш не изменён. `bash tmp/j/ancestry-probe.sh` → инъекция rc128 на `merge-base --is-ancestor` коммита события, foreign rc1 и тот же FAIL, что oracle.

## Сертификат: отказ и повреждённый протокол

В одноразовом toy-мире reviewer подставлена только git-обёртка сертификатного `log`, не общего индекса. `CERT_FAULT=fail` возвращает 127: foreign суд rc1 с тем же FAIL, все документы остались с прежним since — отказ закрыт. `CERT_FAULT=empty` возвращает rc0 и пустой поток: foreign rc0, нарушенный `plans/001-p.md` ложно сужен до B и кеш продвинут, тогда как oracle rc1. Это НЕ дополнительный production-блок: подмена Git/PATH прямо исключена моделью угроз, а штатный git на этом мире не возвращал ложный rc0. Остаток reviewer/architect: сертификатный парсер не отличает пустой успешно прочитанный протокол от обрыва; основной индекс `:1690-1707` такую пустоту дополнительно проверяет. Команда из `tmp/j/repro`: `CERT_FAULT=empty PATH="$PWD/../fault-bin:$PATH" bash ../../../scripts/check_charter.sh --incr "$PWD/../repro.cache" "$PWD"` (перед повтором восстановить кеш значением C). Обёртка делегирует `/usr/bin/git "$@"`, кроме `log -z --format=%x00%H --name-only …` с конечным B вместо HEAD; там при fail делает exit 127, при empty — exit 0 без вывода.

## Собственные мутации и контроль

В отдельном `tmp/j/mutant` каждая мутация наложена отдельно на исходный OBJECT; `nice -n 10 bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo tmp/j/mutant`; честный контроль на OBJECT ниже:
- `__cert_lr != 0` оставляет `__cert_ok=1` вместо 0 → rc0 `CELLS 66 FAILURES 0`. В нормальных клетках сертификатный Git не возвращает ошибку, следовательно отказной предикат батареей не предъявлен. При `judges.policy.testFinding=residual` это ОСТАТОК architect, не самостоятельный FAIL при честном production.
- `__cert_hit=0` вместо `=1` для события вне reachable(S) → rc1, `CELLS 66 FAILURES 5`: d7-boundary, foreign-legal-prefix, foreign-legal-after-base, foreign-cache-landmerge-in-S-B, ahead-violation.
- удалить `mapfile` чтение сертификата → rc1, те же пять красных.
- инвертировать проверку `lane_timer_expired=1` → rc1, `CELLS 66 FAILURES 7`, включая timeout, lane-own-rc124-not-escalation и timeout-kill.

## Границы и измерения

ОСТАТОК: К-02 — укусил в пределах исключения: подмена Git/PATH, как выше; ранее принята также подделка таймерного канала через /proc same-uid. Повтор: в toy `registry/ci-steps.tsv` строка `legkij<TAB>spoof<TAB>1<TAB>printf 'timeout: sending signal TERM to command x\n' > /proc/$PPID/fd/2; exit 124`; `CI_LEGKIJ_TIMEOUT_SECONDS=5 bash ../../../scripts/run_ci_lane.sh spoof` → rc124 за 0 с и ложная `lane: LEGKIJ_TIMEOUT spoof (5s)`. Предыдущий Adv267b уже установил ту же границу; модель угроз исключает same-uid. Обычный stderr и вложенный timeout на этот канал не попадают. Ловец reviewer. Остальные строки НЕ ЗАЩИЩАЕТ назначают ловцов reviewer, CI и orchestrator; никакого нового обещания PR-ускорения, холодного SLA или неразумно большого лимита не делаю.

Зоны: `git diff --stat 99fe543df 956e34ccd`, `git show --stat` каждого из 99689efbf, 87ede9016, 956e34ccd → implementer менял только scripts/check_charter.sh и scripts/run_ci_lane.sh; architect только fixtures/workshop_project/incr_merge_base_267/. Все в соответствующих frozen-зонах. `gen_ci_steps.sh --check`, `verify_ci_parity.sh`, `check_ci_weights.sh`, `check_provodka.sh . contracts/267-incr-okno-merge-base.md`, `check_context.sh` → rc0; parity расхождений 0, веса 182, context FROZEN_SOURCES 167.

Семья 267 по одной команде под nice, с заданными TMPDIR и shellcheck: `--repo .` → rc0 CELLS 66 FAILURES 0; `--model` → rc0 CELLS 66 FAILURES 0; `--stabs` → rc0 STABS 32 ZHIVYH 0; `--catalog` → rc0 CELLS 66 STABS 32; `--sintaksis` → rc0 SYNTAX. Новые стабы: `certificate-pathspec-log` красит land-merge клетку при честных соседях; `lane-any-124-is-timeout` красит собственный rc124 при зелёных timeout и 137. Это позитивный контроль модели, но не доказательство повторного использования индекса 113.

`nice -n 10 bash fixtures/ci_gen_083/red_ci_a_083.sh` → rc0, `083-батарея: ok=142 FAIL=0`. `bash fixtures/charter_fast_113/red_113.sh` и `bash fixtures/_krasnye_113.sh` → обе rc1, 28 клеток, одна красная: `FAIL_КЛЕТКА: В: холодный клон: rc=1 (ожидался 0 — HEAD зелёный по CI)`; В2 именованно пропущена без `RED_113_FULL=1`. Rev267a до нашей дельты уже наблюдал ту же красную В-клетку с холодным клоном и назвал причиной красный charter в локальном клоне без живого origin; этот заранее известный отказ не объявляется регрессом и не скрывается.

NOT_RUN/не завершено: полный В2 (`RED_113_FULL=1`) запущен, результата до подготовки вердикта нет; не заявляю его зелёным. Остальные возможные варианты Git-топологий и гонка одновременного истечения вложенного и внешнего таймера не исчерпаны. Блок К-03 доказан независимо от этих прогонов.
