accept
OBJECT=a7e67e8388fc575b7169489fe9f553927f82f414
СУД: repo=dev-harness; предмет=207; роль=critic; вызов=3/3 (узкий, санкция консультанта ВЫЗОВ-3-207); фаза=v1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra (runtime; независимая сверка трейса оркестратором необходима); сессия=Crit207V3; SHA=a7e67e8388fc575b7169489fe9f553927f82f414; предыдущий=verdicts/critic/contracts-207-v2.md FAIL 84d4357284; арбитраж=verdicts/arbitration/predmet-207-schetchik-git.md f803aa2056; исключение=санкция консультанта ВЫЗОВ-3-207; класс риска=обычный.

## Граница суда и решение

Это узкий суд исполнения решения Arb207, не новый полный поиск. По заданию консультант санкционировал вызов 3; принятие конечной границы владельцем приведено в contracts/207-check-zones-incr-odin-sud-okna.md:52. Фактическую запись HANDOFF и платформенный трейс независимо сверяет оркестратор: этот файл их не подменяет. Архитектор — author двух коммитов кандидата; критик не автор кандидата. Дельта e911d20791..a7e67e8388 меняет только формулировки принятия риска в контракте и листе, не проверки.

Доказанного нарушения решения арбитра в проверенной границе нет. Git 2.43.0, exec-path /usr/lib/git-core. stat -L: /usr/bin/git 2306:2099107, /usr/lib/git-core/git и git-log 2306:2099111; SHA256 всех трёх eb54b535467e0975c1284d4c4d08eea779aeb248a5d34b02e2ee171382e22201. probe.py:44-87 снимает инвентарь до субъекта, сверяет inode либо SHA256, не basename; :200-273 разбирает трассу и раскрытый dispatch.

Прежние мутации адресованы в stabs.tsv и PATERNS probe.py: K0-SUDIT-OKNO → k0, REPLAY-TAC → e14, STDOUT-DUBL → e1, GIT-INYM-PUTEM и GIT-LOG-DUBL → c1; дополнительные атаки прежних судей и арбитра также привязаны, включая SORT/DEDUP, FIRST-CONTRACT-AUTHORS, IGNORE-OTHER-ZONES, COMMAND-V/ENV и TRACE2-OFF. --catalog проверяет кратность всех 30 якорей; eq_cell сравнивает rc и отдельно полные stdout/stderr с каноном, а в модели ещё с базовой дверью. --stabs предъявляет честный контроль перед каждым стабом; отказ измерителя исключением Prerequisite не считается поимкой. Н-39: привязки в коде и TSV, не проза контракта.

--model: h1–h21 зелёны 1/1/1/1, включая прямой git-log, перестановку опций, GIT_EXEC_PATH, /bin/git, command, симлинк, exec -a, глобальные опции, sh/env, xargs, alias и exec-path alias. n1–n4 дали rc 2 NOT_IMPLEMENTED при неизвестном dispatch, обрезке, повреждённом argv и потере PID; k0 зелён 0/0/0/0. --stabs: GIT-LOG-DUBL, GIT-INYM-PUTEM, GIT-ALIAS-DUBL дают ak=2; K0-SUDIT-OKNO rk_rev=1; REPLAY-TAC обнаружен по полным stderr; STDOUT-DUBL по полным stdout.

## Команды и результаты

W = `bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh`. Команды запускались последовательно с TMPDIR внутри копии; во время единственного antiplacebo записи в scratch и параллельных проверок не было.

- `W --model` rc 0: `KLETKI=48 ZELENYE=48 KRASNYE=0`.
- `W --stabs` rc 0: `MUTACII=32 SVJAZI=32 POIMANY=32 ZHIVYH=0`.
- `W --repo .` rc 1: `KLETKI=48 ZELENYE=42 KRASNYE=6`; красные ровно c1–c6; счёт 3/3/3/3, 2/2/0/0, 2/2/2/0, 20/20/20/20, 8/8/8/8, 24/24/24/24. Это ожидаемое красное до реализации, не приёмка production.
- `W --catalog` rc 0: `EQ=16 C=6 H=21 N=4 K0=1 KLETKI=48 STABS=32 PATERNS=30 ANCHORS=1`.
- `bash scripts/pre_critic.sh contracts/207-check-zones-incr-odin-sud-okna.md` rc 0: `КРИТИК: дверь зелёная`.
- `bash scripts/check_sdacha.sh "$PWD" contracts/207-check-zones-incr-odin-sud-okna.md --run` rc 0: `СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=1)`.
- Команды пункта 6 приёмки: check_spec_ready, check_ids, check_ceilings, check_provodka --grammar, check_precision_gate, check_threat_model — каждая rc 0; последняя: `ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 6 буллет(ов)`.
- `npm run check:antiplacebo -- --scope check_zones` rc 0: `барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 42`.

## Собственные мутации измерителя

В одноразовой области только в памяти изменён код probe.py, не кандидат и не модель; для каждой мутации вызвана соответствующая h-клетка с настоящим Git/strace и прежними ожиданиями. Команда `python3 -B "$PWD/.scratch-crit207v3/attacks.py"` rc 0, сырой вывод (время опущено):

```text
identity-basename ('h5-git-log', False, 'ak=0 ≠ 1 (судов окна)', 1.4092650413513184)
adjacent-options ('h6-flag-order', False, 'ak=0 ≠ 1 (судов окна)', 1.3315870761871338)
double-count-alias ('h9-alias', False, 'ak=2 ≠ 1 (судов окна)', 1.2269577980041504)
```

Воспроизводимая сущность трёх замен: в исходнике заменить ровно одно вхождение `return ((stat.st_dev, stat.st_ino) in self.identities or digest in self.digests)` на `return path.name == 'git'`; отдельно заменить `if cmd == 'log' and {'--no-walk', '--stdin'} <= flags:` на `if cmd == 'log' and len(args) > 0 and args[0] == '--no-walk' and '--stdin' in flags:`; отдельно перед `aliases.append((pid, stamp, cmd))` добавить `counts['ak'] += 1`. Для каждой отдельной копии исходника загрузить её через compile/exec, создать Battery и Runner, затем вызвать `git_form_cell` с соответствующим именем и `GIT_FORMS[имя]`. Проверялся отказ честной формы при сломанном измерителе, не мутация production. Полный исходник одноразового драйвера был удалён вместе со scratch.

СОВЕТ contracts/207-check-zones-incr-odin-sud-okna.md:33 — сохранить эти три пойманные мутации измерителя как адресные регрессионные стабы, если архитектура батареи предусматривает проверку собственного нормализатора. Это необязательное усиление; h5/h6/h9 уже различают указанные повреждения. Подробнее .review/2026-11-22-143.md.

## Карта классов

К-01: чисто — pre_critic, check_sdacha --run и двери формы rc 0.
К-02: чисто — вход: решение Arb207 §1–4 и принятое слово владельца в задании.
К-03: без изменений с вызова 2 — регресс check_zones 42/42 rc 0.
К-04: без изменений с вызова 2 — precision rc 0.
К-05: без изменений с вызова 2.
К-06: чисто — n1–n4 rc 2 NOT_IMPLEMENTED, --model rc 0.
К-07: чисто — --model k0 и c2 зелёные, 0/0/0/0 и 1/1/0/0 соответственно.
К-08: чисто — --stabs rc 0, git-log и alias дубли пойманы ak=2; свои h5/h6/h9 мутации красны.
К-09: чисто — --model rc 0; --stabs ловит K0 и REPLAY-TAC.
К-10: чисто — --stabs ловит STDOUT-DUBL по байтам.
К-11: чисто — вход: probe.py eq_cell, канон снимается до субъекта; --repo e1 зелёная.
К-12: чисто — вход: strace и инвентарь inode/SHA256, probe.py:44-273.
К-13: н/п — секреты не предмет.
К-14: чисто — --model h1–h21 зелёны, в том числе alias без двойного счёта.
К-15: чисто — --model 48/48/0, --stabs 32/32/32/0, --repo 48/42/6, --catalog rc 0.
К-16: чисто — вход: класс обычный и принятое владельцем ограничение из контракта.
К-17: без изменений с вызова 2 — архитектурная модель 188 не меняется.
