accept
OBJECT=5a4d218619a9e6b15aacb3beb2f7088c8dcd2821
СУД: repo=dev-harness; предмет=130; фаза=реализация v2; роль=adversary; вызов=3; сессия=Adversary130v3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=5a4d218619a9e6b15aacb3beb2f7088c8dcd2821; предыдущий=94eebf002d5476a9cb7f91122955b8edce4fb11e

## Основание и границы

Повтор ограничен закрытием доказанного LF-дефекта и взаимодействием ленда 260 с неизменённой реализацией 130; самостоятельного нового полного поиска нет. Блокирующего нарушения контракта в произведённых проверках не обнаружено. `judges.policy.testFinding=residual`; тестовые замечания сами по себе не блокируют. Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary в контракте 130 нет. R-4 о сквозной done/ленд-цепочке и иных читателях — остаток К-03, ловец консультант, не предмет этой проверки.

## OBJECT и дельта

После перехода на назначенную судейскую ветку `git log --format='%h %an|%cn %p %s' --first-parent -3` показал 5a4d21861 orchestrator|orchestrator (родители 6b3b0ff49 и d8dc522eb), далее 6b3b0ff49 reviewer|reviewer и c18e3e3fd adversary|adversary. `git rev-list --parents -n1 HEAD` подтвердил полные SHA 5a4d218619a9e6b15aacb3beb2f7088c8dcd2821 6b3b0ff495f35d5a8333a12923fe839a995ce87a d8dc522eb0e2c420bcc5cf66aef740ba55068f7e. `git diff --stat d8dc522eb HEAD`: 24 файла, +1883/-55, дельта 260. `git diff --quiet d8dc522eb HEAD -- scripts/gitw_teg_130.sh scripts/gitw contracts/130-teg-posle-teksta.md fixtures/workshop_project/teg_posle_teksta_130/` — rc 0.

Просмотр изменённых `pre_judge.sh` и `zamok_predmeta.sh`: новый dispatch `architecture-prepare|architecture-verdict` явно отделён от штатного `verdict`; внешний путь замка выбирается явной парой `REPOSITORY`/`PR`, для внутреннего объекта оставлен прежний D9. Чтения гарда 130 или специальных изменений проводки `wip/130/*` в данных изменениях не обнаружено. Судейский preflight перед коммитом предъявлен отдельно ниже; отсутствие найденной связи не является доказательством всех комбинаций замка.

## Живое воспроизведение

`python3 -B .probe130.py`: изолированные локальные bare-цели и клиенты, на main по два имени и accept критика, тег указывает на тот же коммит; реальный `bash scripts/gitw push origin refs/tags/frozen/contracts/130/1`, после него независимый `git show-ref --verify` на цели. Результат:

```
'extra=130-evil<LF>.md' rc=1 target_rc=128
gitw ТЕГ-ОТКАЗ: frozen/contracts/130/1: текст не в main цели: под тегом файлов contracts/130-*.md: 2 (нужен ровно один)
'130-v2-draft.md'     rc=0 target_rc=0
'130-v1-draft.md'     rc=1 target_rc=128 (n=2)
'130-v02-draft.md'    rc=0 target_rc=0
'130-v2-draft.md.bak' rc=0 target_rc=0
'contracts/nested/130-other.md' rc=0 target_rc=0
```

Блок вызова 1 на буквальном LF закрыт: тег на цели не появился. `scripts/gitw_teg_130.sh:83,88` использует `ls-tree -z` и `mapfile -d ''`. В задании сказано считать `v02`, `.md.bak` и вложенный путь, но это противоречит frozen 130/2 §Грамматика: ведущий ноль допустим для десятичного k≥2, `.bak` и вложенный путь не принадлежат исходному множеству прямых `NNN-*.md`. Наблюдаемые допуски соответствуют контракту, а не этой оговорке задания.

## Независимость и CI

`bash scripts/models_actual.sh --tsv --bind --session Adversary130v3` rc 0 — две строки `adversary openai-codex/gpt-6.1-terra allowed Adversary130v3 5a4d218619a9e6b15aacb3beb2f7088c8dcd2821`; назначение advisor в config/agent_models.json также Terra. Модель роли совпадает с фактической.

`gh run list --branch wip/int-130/v3/orchestrator` rc 1: в изолированной копии нет remote; повтор с явно установленным репозиторием `gh run list --repo a3ka/dev-harness --branch wip/int-130/v3/orchestrator` rc 0: run 50471714308, `in_progress`, PR, 14m26s, 2026-12-19T10:47:02Z. Это снимок состояния, не зелёный CI.


`gh run view 50471714308 --repo a3ka/dev-harness --json headSha,status,conclusion,workflowName,url` rc 0: headSha точно OBJECT, status `in_progress`, conclusion пустой.

## Батареи и контроль

Перед тяжёлым прогоном `sleep 120`: load1 12.12, диск 78%. Отдельный `git clone --no-hardlinks --no-local` с собственным `.git`, checkout --detach OBJECT. Все одноразовые файлы и TMPDIR располагались внутри собственной разрешённой копии, а не в запрошенном внешнем /tmp; ниже результаты фактически исполненных команд. `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

```
B --repo . --seed 7   rc=0 ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0
B --model --seed 7    rc=0 ИТОГ 130 (модель): клеток 83, сошлось 83, расхождений 0
B --stabs --seed 7    rc=0 ИТОГ 130 (стабы): стабов 56, поймано 56, непойманных 0
B --catalog           rc=0 CELLS 83; STABS 56
```

B = `bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh`. Это позитивный контроль продукта и честной модели и прогон адресного пакета мутаций, в т.ч. старого механизма без `-z`; соседние корректные случаи в батарее также проверены. Каталог определяет привязки по коду podmena.py, не по прозе.

```
bash fixtures/gitw/red_gitw_obmen.sh                         rc=0: батарея зелёная (г0-г28б + 38 стабов)
bash fixtures/_krasnye_045.sh <clone>/scripts/gitw          rc=0: итог: 1 файлов, провалов 0
bash fixtures/check_no_leak/red_dver_retake_ahead.sh        rc=0: а0..а10, два прогона
bash fixtures/check_metering/red_home_raskrytie_064.sh      rc=0: ЗК зелёный, С1-С4 пойманы
bash fixtures/workshop_project/dver_brifa_203/red_dver_brifa_203.sh --repo .  rc=0: CELLS=21 STABS=0 FAILURES=0 ZHIVYH=0
```

071 не запускался (необязательный, длительный); сетевой push реального frozen-тега не выполнялся. Совпадение дерева и успех батарей не доказывают корректность всех возможных входов.

## Преддверие

`bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-вердикт>` rc 0: `VERDICT_BRANCH=wip/130/adversary`.


## Своя адресная мутация

`python3 -B .mutation130.py`: в отдельной копии scripts обе `mapfile -d '' -t names < <(objgit ls-tree -z --name-only` независимо заменены на `mapfile -t names < <(objgit ls-tree --name-only`; production и тест не менялись. B `--repo <copy> --seed 7 --cell c68-dva-lf`:
```
honest rc=0: КЛЕТКА c68-dva-lf: СОШЛОСЬ; клеток 1, сошлось 1, расхождений 0
line-oriented rc=1: КЛЕТКА c68-dva-lf: РАСХОЖДЕНИЕ — publish rc=0, ожидался 1; ... [new tag] frozen/contracts/244/1 -> frozen/contracts/244/1; клеток 1, сошлось 0, расхождений 1
```
Эта отдельная подмена воспроизводит прошлый ошибочный механизм и поймана соответствующей клеткой; отказ не произошёл на честном положительном контроле.

`env PATH=/nonexistent /bin/bash <absolute-B> --repo <clone> --seed 7` rc 2: `dirname: command not found`, `NOT_IMPLEMENTED: нет git в PATH`; отсутствие инструмента не засчитано успехом. Остальные классы и подробные независимые мутации предыдущего вызова заново не искались на неизменённой поверхности, как и требует scoped-повтор.
