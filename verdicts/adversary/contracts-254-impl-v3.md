FAIL
OBJECT=3d43e3cc7b7c70a0ab991c5c7fa04682d6d13812
СУД: repo=dev-harness; предмет=254; фаза=реализация; роль=adversary; вызов=3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary254c; SHA=3d43e3cc7b7c70a0ab991c5c7fa04682d6d13812; предыдущий=Adversary254b FAIL (6df3573f7, OBJECT af5de61dd)

## Таблица

| Проверка | Результат |
|---|---|
| Предыдущий блок | Частично закрыт: прежнее репро с каталогом preview.tmp теперь rc1 PROMOTE_FAILED, все четыре измеренных файла прежние; три поздних отказа с успешной компенсацией тоже откатываются. Отказ самой компенсации нарушает И3 — блок ниже. |
| Остатки слотов | i=113/184 теперь слоты 3495/13495. Независимый поиск i=179/243 нашёл слот 14255; проверка опубликованной identity дала STAGE_FAILED, повтор той же identity принят. Docker не запускался. |
| Порты станции | HTTP/HTTPS согласованные и IPv6 приняты; ftp и 65536 отвергнуты NEEDS_ENV, 0 отвергнут схемой. Однако URL с переводом строки, пустым портом и userinfo приняты — остаток ниже, вопреки требованию задания отказать эти входы. |
| Мутации production | 9 из 10 применённых отдельно обнаружены соответствующей клеткой и имеют зелёного соседа; отсутствие preflight переживает свою клетку. Отдельная мутация порядка reload обнаружена. Подробности ниже. |
| Регресс | B --repo и --model rc0 CELLS 40 FAILURES 0; --stabs rc0 STABS 39 ZHIVYH 0, LIVE_ORACLE_STABS 13 ZHIVYH 0; остальные двери ниже. Это синтетика, не station live. |
| Зона | `git log --format='%h %an %s' --name-only 105f3fa40..3d43e3cc7` rc0: implementer — ops/server, architect — fixtures, orchestrator — registry/CI, как в frozen-зонах. `git diff frozen/contracts/254/1 3d43e3cc7 -- contracts/254-stend-avto.md` пуст, rc0. |

## БЛОКИРУЕТ: отказ компенсации после promote оставляет опубликованную новую пару

ОБЯЗАТЕЛЬСТВО: И3 при PROMOTE_FAILED требует, чтобы active/checkpoint/preview не продвигались, а прежний контур оставался доступным. Состояние достижимо без злонамеренного adapter: отказ записи после предварительной проверки и независимый отказ операции повторного promote прежней пары. Класс причины — компенсационная операция может отказать; `rollback_publication` подавляет `AdapterFailure`, после чего `discard_candidate` снимает уже опубликованного кандидата. Исправление должно обеспечивать прежний контур и согласованные байты также при отказе восстановления, а не лишь проверять возможность записи заранее.

СОСТОЯНИЕ: синтетический fixture World, два локальных Git origin, pending back; первая операция promote успешна, fixture создаёт каталог checkpoint.tmp после preflight, а второй promote возвращает корректный именованный отказ PROMOTE_FAILED. Это отказ доверенного adapter, не подделка положительного ответа. Команда из корня OBJECT (без Docker/PG/браузера):

```sh
python3 -B - <<'PY'
import sys, tempfile
from pathlib import Path
r=Path.cwd(); sys.path.insert(0,str(r/'fixtures/workshop_project/stend_avto_254'))
from probe import World
with tempfile.TemporaryDirectory(dir=r/'.git') as t:
 w=World(Path(t)); w.merge('back')
 u=w.path/'upstream.caddy'; u.write_text('old upstream\n')
 paths=[w.path/'active.json',w.path/'state/preview.json',w.path/'state/checkpoint.json',u]
 before=[p.read_bytes() for p in paths]
 w.settings(block_after_promote='checkpoint')
 p=w.path/'adapter'; s=p.read_text()
 needle="if operation == 'promote' and settings.get('failure') != operation:\n"
 inject="if operation == 'promote' and (world / 'active-before-promote').exists() and target == json.loads((world / 'active-before-promote').read_bytes()):\n    print(json.dumps({'version': 1, 'ok': False, 'reason': 'PROMOTE_FAILED', 'candidate': target['back'] + '-' + target['mob']}))\n    raise SystemExit(0)\n"
 assert s.count(needle)==1; p.write_text(s.replace(needle,inject+needle))
 q=w.invoke(['bash',str(r/'ops/server/user/stend-avto')])
 print('rc',q.returncode,q.stdout.strip())
 print('changed active,preview,checkpoint,upstream',[p.read_bytes()!=v for p,v in zip(paths,before)])
 print('operations',[x['operation'] for x in w.events()])
PY
```

НАБЛЮДЕНИЕ: внешняя команда rc0, вложенный reconcile rc1 `RED: PROMOTE_FAILED`; changed `[True, False, False, True]`; операции `build, stage, ready, login, home, promote, promote, discard`. Вместо требуемой прежней пары active/upstream указывают на нового кандидата, которого затем снимают. Fixture независимо свидетельствует эффекты, реальная доступность HTTP/Compose не измерялась. Это не просто зелёная мутация теста: воспроизведено на неизменённом production OBJECT. Вариант с успешной компенсацией при тех же трёх поздних отказах: rc1 PROMOTE_FAILED, changed `[False, False, False, False]`, две promote и discard.

Дополнительная проба той же границы: SIGTERM родителю непосредственно после первого успешного эффекта fixture promote — вложенный rc -15, stdout пуст, changed `[True, False, False, True]`; без SIGKILL. Это отдельное наблюдение прерывания, а не утверждение, что в этом процессе был выдан RED. Прерывание между самими двумя rename отдельно не измерено.

## Собственные мутации и остатки

Каждая — отдельная копия production в `.git/scratch-adv254c/mutant`, AST parse rc0 до исполнения; `B --repo <копия> --case <цель>` и тот же мутант с честным соседом. B = `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`.

| Мутация | Цель rc / наблюдение | Сосед rc |
|---|---|---|
| убрать restore preview | post-promote-checkpoint-failed rc1 PROMOTE_FAILED_CHANGED_PREVIEW | publication-success 0 |
| убрать restore checkpoint | post-promote-attempt-failed rc1 PROMOTE_FAILED_CHANGED_CHECKPOINT | publication-success 0 |
| убрать компенсацию promote | post-promote-preview-failed rc1 PROMOTE_FAILED_CHANGED_ACTIVE, PROMOTE_FAILED_CHANGED_UPSTREAM | publication-success 0 |
| убрать preflight | promote-preview-failed rc0 GREEN | publication-success 0 |
| 10000 слотов | candidate-slot-collision rc1 COLLIDING_API_PORT, COLLIDING_PREVIEW_PORT | candidate-repeat 0 |
| игнорировать неявный порт | station-ports-mismatch rc1 URL_PORT_MISMATCH_ACCEPTED | station-ports-match 0 |
| reload после публикации | adapter-reload-failed rc1 RELOAD_CHANGED_UPSTREAM | adapter-promote-success 0 |
| константная identity | candidate-identity rc1 SHARED_PROJECT/NETWORK/VOLUME/API_PORT/PREVIEW_PORT/WEB_DIR | candidate-repeat 0 |
| убрать first-parent membership | side-parent rc1 RESULT_MISMATCH и др. | back 0 |
| убрать flock | busy rc1 RESULT_MISMATCH | back 0 |
| убрать login | login-failed rc1 RESULT_MISMATCH и др. | skip 0 |

ОСТАТОК, ловец architect: нейтрализация preflight не поймана клеткой promote-preview-failed, поскольку та проверяет итог после успешной компенсации, но не запрещает promote при заведомом отказе записи. Зелёная мутация сама по себе не блокирует (testFinding=residual); реальный блок выше установлен отдельно. Штатные `--stabs` мутируют reference/model, не заменяют эти production-мутации.

ОСТАТОК, ловцы architect и оператор live: `load_deploy` с валидной схемой принимает `apiUrl='http://x\n.evil', apiPort=80`, `http://x:` и `http://u:p@x:80`, хотя задание вызова ожидает NEEDS_ENV для таких адресов. Нормальные `http://x` и `http://[::1]:80` тоже приняты; `http://x:0`, `http://x:65536` дают NEEDS_ENV через схему, `ftp://x` — NEEDS_ENV. Команда пробы: загрузить `ops/server/stend/adapter/stend_adapter.py` через importlib, записать `ops/server/stend/config/deploy.json.example` с этими apiUrl/apiPort и согласованными previewUrl=https://x/previewPort=443 в приватный temp-файл и вызвать `load_deploy()` при STEND_AVTO_DEPLOY на него; результаты получены rc0 у внешней пробы. Публикация с такими URL не исполнялась, нарушение обязательства frozen по фактическому эффекту не доказано; блок не объявляется.

Пробы отказа: fixture adapter exit 127 и exit 1 дают rc1 FORMAT_CHANGED, отсутствующий executable rc2 NEEDS_ENV, пустой checkpoint rc1 SOURCE_FAILED, пустой response `{}` rc1 FORMAT_CHANGED; active/preview/checkpoint не изменились. Подмена доверенного adapter ответом ok с чужим candidate дала BUILT и изменение preview/checkpoint, но этот adapter не совершал promote; это вне границы компрометации доверенного adapter и не заявляется production-блоком. В контракте нет строк К-NN `НЕ ЗАЩИЩАЕТ` с ловцом adversary, sourceCanon и архитектурный компонент 188 не объявлены.

## Регресс и окружение

Тяжёлые штатные двери последовательно в `env -i` с PATH, HOME=<pwd>/tmp/h, TMPDIR=<pwd>/tmp/t, LANG=C.UTF-8, pinned shellcheck 0.11.0, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700. `B --catalog`, `--sintaksis` rc0; `--installation` rc0 INSTALL_FILES 15 FAILURES 0; `--live` без среды rc2 UNMEASURABLE NEEDS_ENV, NOT_RUN. `hygiene.sh` rc0; `context.py` rc0 MISSING 0 EXTRA 0. `check_sdacha.sh . contracts/254-stend-avto.md --run` rc0 двери=11 карта=17/17 дельта=3; `check_spec_ready.sh`, `check_provodka.sh --grammar`, `check_threat_model.sh`, `check_ceilings.sh`, `gen_ci_steps.sh --check` rc0. `systemd-analyze verify` двух юнитов и `node --check ops/server/stend/probe/login_home.cjs` rc0. Отдельный `docker compose --project-name <identity> --file <rendered> config --quiet` rc0, рендер через production stage с подменённым внешним вызовом, daemon и контейнеры не запускались.

## НЕ проверено

Реальные Docker/PG/браузер/Caddy, station live и согласование; физические ENOSPC/EROFS, права и EXDEV, KeyboardInterrupt, SIGTERM именно между rename, повтор после прерывания, параллельность за пределом штатных клеток, независимая проверка содержимого и уборки preflight-файлов. Замеры компенсации и SIGTERM выполнены на синтетической доверенной границе, не объявляются проверкой доступности живого маршрута. Старые границы НЕ ЗАЩИЩАЕТ: host/root/main/PATH/скомпрометированный adapter — ловцы изоляция/reviewer; доменный auth и визуальная точность — продуктовые контракты/reviewer; tunnel/Expo и согласование — консультант, --live до включения. Модельная независимость других судей отдельно не устанавливалась.
