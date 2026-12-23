accept
OBJECT=d417e2a587ca3272dbf8455a8a0d200a33aff9e1
СУД: repo=dev-harness; предмет=267; фаза=реализация; роль=adversary; вызов=4; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv267e; SHA=d417e2a587ca3272dbf8455a8a0d200a33aff9e1; предыдущий=wip/267/adversary-v3 c1fb37ff9

Повтор по дельте §246, вне счёта; новый поиск ограничен изменённой семантикой сертификата. sourceCanon не объявлен. Своя копия `tmp/adv267-copy`, ветка `wip/267/adversary`, исходный HEAD=OBJECT. `bash scripts/pre_judge.sh setup --repo "$PWD" --object d417e2a587ca3272dbf8455a8a0d200a33aff9e1 --subject 267 --role adversary` → rc0. `bash scripts/models_actual.sh --tsv --bind --session Adv267e` → rc0, полный вывод:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv267e	d417e2a587ca3272dbf8455a8a0d200a33aff9e1
adversary	openai-codex/gpt-6.1-terra	allowed	Adv267e	d417e2a587ca3272dbf8455a8a0d200a33aff9e1
```

## К-03 — закрыт на адресном воспроизведении

Контракт Frontier требует общего индекса 113. `bash /tmp/dev-harness-verify/orch/rev267-repro/repro_merge_cert.sh "$PWD" "$PWD/tmp/j/repro"` → rc0 пробника: oracle rc1, fast rc1, foreign rc1; все называют land-merge документа; чужой кеш `895ad1c1` не изменён; AGENTS и ROADMAP имеют since=B. `bash /tmp/dev-harness-verify/orch/probes267/probe_trace_toy.sh "$PWD" "$PWD/tmp/j/repro" "$PWD/tmp/j/repro.cache"` → rc0 пробника, субъект rc1, `обходов log --name-only: 1`; единственный индексный вызов — `git log -z --format=%x00%H --name-only --no-renames --diff-filter=MD --diff-merges=first-parent HEAD`. Предыдущая находка предъявляла два обхода. B достижим от HEAD как merge-base; событие, достижимое от B, достижимо и от HEAD по транзитивности.

## Контроль предмета и собственная атака

Все тяжёлые команды по одной, `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

- `bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo .` → `CELLS 71 FAILURES 0`; `--stabs` → rc0 `STABS 35 ZHIVYH 0`. В первой команде зелёные d7-boundary, ahead-violation, foreign-clean и land-merge; инъекции rc128 от S/B и rc127 индекса сохранили полный диапазон, отказ или FAIL и кеш. В `--stabs` второй log, fail-open ancestry и индекса красили назначенные клетки при зелёных соседях. Это проверка честного OBJECT и позитивный контроль; не утверждается, что она исчерпывает топологии.
- Собственная мутация в отдельном `tmp/j/mutant` от OBJECT: в `scripts/check_charter.sh` заменить `[ "$__cert_b" -eq 0 ] && continue` на `[ "$__cert_b" -eq 1 ] && continue`, инвертировав границу достижимости из B. `bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo "$PWD/tmp/j/mutant" --case foreign-cache-landmerge-in-S-B` → rc1, `RED foreign-cache-landmerge-in-S-B`, причины `CACHE`, `VERDICT`, `CELLS 1 FAILURES 1`: дефектный субъект rc0 с сузившимся планом вместо oracle rc1. Честный сосед этой же клетки зелёный в полном прогоне выше.
- `python3 tmp/j/path_probes.py` → rc0: независимое воспроизведение land-merge с именами `plans/001-p space.md` и `plans/001-p<LF>line.md`: полный oracle, полный fast и foreign каждый rc1, все показали FAIL для плана, кеш не изменён. Для имени с байтом FF все три дали rc1, кеш сохранён; вывод фильтра пробника отметил `binary file matches`, поэтому точное множество FAIL для этого входа здесь не заявляю. Первый вариант пробника ошибочно не заключал имена в кавычки и не являлся свидетельством; результаты выше — после исправления quoting. Пробник и миры находятся в собственной копии `tmp/j`.
- `git diff --stat 956e34ccdc9484d503dbcb4f06d08907137c5044 d417e2a587ca3272dbf8455a8a0d200a33aff9e1` и `git log --format='%h %an %s' ...` → rc0: implementer изменил только `scripts/check_charter.sh`; architect — только `fixtures/workshop_project/incr_merge_base_267/`; оба внутри frozen-зон.

ОСТАТОК: К-02 — укусил в ранее измеренном исключённом случае: Adv267c подменил Git/PATH тем же uid, усёк успешный поток до пустого и получил ложное сужение; команда и результат приведены в `/tmp/dev-harness-verify/orch/adv267c-verdict.md`, раздел «Сертификат: отказ и повреждённый протокол». Модель угроз явно исключает компрометацию same-uid/Git/PATH; ловец reviewer. Повторять подмену не требовалось. Тот же остаток содержит ранее измеренную подделку канала таймера same-uid; ловец reviewer. Холодный default 120с и PR-SLA не доказаны, ловцы CI/orchestrator по контракту.

Предыдущий судья уже проверил полный регресс, отдельные инъекции и мутации на этом OBJECT; повторены выборочные контроли, а не весь круг. Полный В2 113 заново не запускался: измерение оркестратора `/tmp/dev-harness-verify/orch/v2-267.log` — быстрый проход 24с rc0, полный oracle по живой истории превысил жёсткий timeout 3600с, rc124, отчего клетка rc1; остальные 27 клеток зелёные. Критерий 267 не требует именно полного В2; И3 предъявлен батареей 267 и игрушечной историей. Это предсуществующее ограничение измерения, не объявляю В2 зелёной. Иные возможные варианты топологий и формы обрыва не исчерпаны.
