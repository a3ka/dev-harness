accept
OBJECT=7593c5d9582f17997e1364c43ef0b489e375f1f3
СУД: repo=dev-harness; предмет=264; фаза=реализация (замороженный 264/1); роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv264a; SHA=7593c5d9582f17997e1364c43ef0b489e375f1f3; предыдущий=-

Проверено в собственной копии на wip/264/adversary. Предмет не правился. Блокирующее нарушение production не доказано.

## К-08 — ОСТАТОК architect: несамостоятельный ловец автора merge

При честном production нарушений не обнаружено; `config/judges-policy.json` задаёт `testFinding=residual`. Отдельно удалён лишь предикат `if git_out(repo, 'show', '-s', '--format=%an', current).decode('utf-8', 'replace').strip() == REVIEW_ROLE:` в `sync_tail`, заменой на `if False:` в одноразовом клоне. `bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo tmp/mut` → rc 0, `CELLS 54 FAILURES 0`; `lib/reviewer-merge` и `shell/reviewer-merge` остались зелёными с SUBJECT_RC 1. Честный production и модель по 54 клетки также зелёные. Причина наблюдаемой нечувствительности: отдельная прежняя `reviewer_commits` отвергает эти миры по затронутым кодовым путям. Это не доказательство допуска невалидного production и не блок 264; нужна различающая клетка, если достижим честный по остальным фактам мир, где лишь новый предикат является решающим.

## Проверки

- `git diff --stat a81157d24..7593c5d9582f17997e1364c43ef0b489e375f1f3` → rc 0, один `scripts/lib_fast_track.py`, +118/−11. Текущий `origin/main` продвинулся 266: прямой `git diff --stat origin/main..OBJECT` показал 20 путей; merge-base с OBJECT именно a81157d24. Это не правки предмета.
- 264 `--repo .` и `--model` → rc 0, `CELLS 54 FAILURES 0`; `--catalog` → rc 0, `CELLS 54 STABS 36`; `--stabs` → rc 0, `ZHIVYH 0`, все 36 CONTROL/NAMED_RED/HONEST_NEIGHBOR True. `--sintaksis` с закреплённым VALIDATE_STD_SHELLCHECK → rc 0. Первоначальный запуск без переменной дал rc 2 `VALIDATOR_MISSING: shellcheck`, не дефект предмета.
- Чистый клон a81157d24, 264 `--repo tmp/base --before-implementation` → rc 0, `CELLS 54 FAILURES 20`, `BEFORE_EXACT True UNEXPECTED [] MISSING []`.
- 259 `red_fast_done_reviewer_259.sh --repo .` → rc 0, `CELLS 665 FAILURES 0`. Семья 258 на независимом чистом клоне a81157d24 и на OBJECT: каждый `red_fast_track_258.sh --repo .` → rc 1, `CELLS 246 FAILURES 3`; совпадают ровно `norms`, `route-five-steps`, `reviewer-real-test`. Это предсуществующее вне области 264, не регресс.
- Живые одноточечные мутации в отдельном клоне production: смягчение arity, разрешение чужого Q, отключение сравнения дерева, разрешение линейного кода, отключение replay при verdict-only и допуск разрешения конфликта делают соответствующие `--repo tmp/mut --case lib/{octopus,foreign-parent,evil-merge,code-before-merge,code-after-merge,evil-main-drop,conflict-resolution}` красными rc 1 с SUBJECT_RC 0; сосед `lib/sync-main` остаётся зелёным rc 0. Перестановка P/Q красит негатив и также честный сосед. Снятие только авторской проверки и проверки конца first-parent остаётся зелёным на адресных клетках вследствие иных guard; для автора отдельно прогнан полный набор выше. Мутации mode/binary целиком отключали tree equality, поэтому свидетельствуют о полном сравнении, не о самостоятельных mode/binary предикатах.
- На реальном Git-DAG `sync_tail` принял canonical merge с пустой дельтой, 30 последовательных пустых canonical merges и canonical merge с symlink, gitlink, пробелом и Unicode в путях (каждая команда rc 0). Это проверки внутреннего шва, не дополнительные полноценные CLI-миры. NUL не может находиться в имени пути Git.
- На `lib/evil-merge` наблюдатель → rc 1, stdout пустой, stderr `FAST_TRACK_REVIEW tail`; отдельные до/после `git count-objects -v`, `git for-each-ref`, snapshot рабочего дерева/index/config и полные байты object DB равны. Инструментальный сбой `merge-tree` rc 127 → Refusal rc 2 `NOT_DETERMINED: git`, raw stderr не напечатан; принудительный rc 1 → Refusal rc 1 `FAST_TRACK_REVIEW tail` (вспомогательный скрипт печатает фиксированную метку `rc 127` даже при FAIL_RC=1).
- Нечитаемый TMPDIR: непосредственный `sync_tail` на canonical merge → rc 0, Python tempfile выбрал `/tmp`. Полный `lib/sync-main` в таком окружении остановился раньше replay на rc 1 `FAST_TRACK_CI`; этот опыт не удостоверяет поведение публичного шва при достижении replay.

## Границы

Отдельная подмена только изменённых путей вместо полного tree OID и отдельное подавление rc2 в production-мутанте не исследованы; отсутствие отдельной проверки не выдано за зелёную. Фикстуры проверяют обе CLI и побочные эффекты; путь линейного verdict-only на обеих CLI зелёный, побайтная идентичность всей старой реализации не заявляется.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv264a` → rc 0, полный вывод:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv264a	7593c5d9582f17997e1364c43ef0b489e375f1f3
adversary	openai-codex/gpt-6.1-terra	allowed	Adv264a	7593c5d9582f17997e1364c43ef0b489e375f1f3
```
