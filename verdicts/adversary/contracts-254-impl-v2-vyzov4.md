accept
OBJECT=7498c3e5ae44008e331c659dc99f6818ef83dc53
СУД: repo=dev-harness; предмет=254; фаза=реализация v2; роль=adversary; вызов=4 (узкий №4 сверх капа по R-0924); сессия=Adversary254d; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=7498c3e5ae44008e331c659dc99f6818ef83dc53; предыдущий=verdicts/adversary/contracts-254-impl-v3.md (FAIL; арбитраж predmet-254-otkaz-kompensacii.md; слово R-0924)

## Вердикт и граница

Нового воспроизведённого нарушения И-пункта на неизменённом OBJECT в разрешённой узкой дельте не найдено. Старый блок двойного отказа не исправлен кодом, но адресно исключён из гарантии И3 словом владельца R-0924 и v2; это не подтверждение доступности станции. И3 сохраняет фазовые отказы, запрет преждевременной публикации, одиночный отказ при успешной компенсации и И5. Исключение требует одновременно успешного promote, отказа последующей записи публикации и отказа компенсационного promote прежней пары; не любой отказ записи. К-16 требует операторского восстановления до возобновления публикаций; обнаружение и восстановление согласуются консультантом и оператором до enable. TestFinding=residual: выживший мутант сам по себе не блокирует. Предыдущий полный суд — `git show 25784691a:verdicts/adversary/contracts-254-impl-v3.md`; данный вызов не повторяет все его атаки.

## Дельта и двойной отказ

`git diff 3d43e3cc7 4436d5161 --stat` rc0: контракт, README и комментарии adapter; `git diff 3d43e3cc7 7498c3e5ae44008e331c659dc99f6818ef83dc53 -- ops/server` rc0: только README и комментарии adapter. Независимая проверка `ast.dump(ast.parse(git show 3d43e3cc7:ops/server/stend/adapter/stend_adapter.py), include_attributes=False)` против AST файла OBJECT: `AST_EQUAL True`, rc0. Других изменений в ops/server нет. И5 не менялась.

Повтор в синтетических Git-мирах, fixture adapter; не реальный Docker/PG/HTTP. Запуск из корня с внешним TMPDIR:

```sh
python3 -B - <<'PY'
import sys, tempfile, json, stat
from pathlib import Path
r=Path.cwd(); sys.path.insert(0,str(r/'fixtures/workshop_project/stend_avto_254'))
from probe import World
for double in (False,True):
 with tempfile.TemporaryDirectory() as t:
  w=World(Path(t)); w.merge('back')
  u=w.path/'upstream.caddy'; u.write_text('old upstream\n')
  paths=[w.path/'active.json',w.path/'state/preview.json',w.path/'state/checkpoint.json',u]
  before=[p.read_bytes() for p in paths]
  w.settings(block_after_promote='checkpoint')
  if double:
   p=w.path/'adapter'; s=p.read_text()
   needle="if operation == 'promote' and settings.get('failure') != operation:\n"
   inject="if operation == 'promote' and (world / 'active-before-promote').exists() and target == json.loads((world / 'active-before-promote').read_bytes()):\n    print(json.dumps({'version': 1, 'ok': False, 'reason': 'PROMOTE_FAILED', 'candidate': target['back'] + '-' + target['mob']}))\n    raise SystemExit(0)\n"
   assert s.count(needle)==1; p.write_text(s.replace(needle,inject+needle))
  q=w.invoke(['bash',str(r/'ops/server/user/stend-avto')])
  a=w.path/'state/attempt.json'; record=json.loads(a.read_text())
  print('double',double,'rc',q.returncode,'stdout',q.stdout.strip(),'changed',[p.read_bytes()!=v for p,v in zip(paths,before)],'ops',[x['operation'] for x in w.events()],'attempt',record,'mode',oct(stat.S_IMODE(a.stat().st_mode)))
PY
```

Внешняя команда rc0. Одиночный отказ: reconcile rc1 `RED: PROMOTE_FAILED`, changed active/preview/checkpoint/upstream `[False, False, False, False]`. Двойной: rc1 `RED: PROMOTE_FAILED`, changed `[True, False, False, True]`. В обоих: `build stage ready login home promote promote discard`; attempt имеет target/at/rc=1/reason=PROMOTE_FAILED, mode 0600. Последнее — воспроизведение принятого риска, а не наблюдение реальной доступности; автоматическое восстановление не проверено. Штатные клетки трёх post-promote отказов с работающей компенсацией зелёные.

## Остатки

ОСТАТОК: К-08 — укусил; ловец architect. Создана отдельная копия `ops` в `tmp/j/mutant`, в её `ops/server/stend/stend_avto.py` замена единственного `if not preflight_publication(state, target):` на `if False:`. `B --repo "$PWD/tmp/j/mutant" --case promote-preview-failed` rc0 `CELL promote-preview-failed GREEN`; сосед `--case publication-success` rc0 GREEN. Оракул проверяет конечный откат, не отсутствие излишнего promote при заранее известном отказе записи. Данный мутант не доказывает нарушение неизменённым OBJECT; это остаток проверки, не FAIL.

ОСТАТОК: К-12 — укусил; ловцы architect и оператор live. Отдельная `python3 -B` проба загрузила `ops/server/stend/adapter/stend_adapter.py` через importlib, создала временный файл на основе `ops/server/stend/config/deploy.json.example`, задала `apiPort=80`, `previewUrl=https://x`, `previewPort=443` и по очереди передала значения `apiUrl` функции `load_deploy()`: `http://x\n.evil`, `http://x:`, `http://u:p@x:80` — ACCEPT; контроль `http://x`, `http://[::1]:80` — ACCEPT, `ftp://x` — NEEDS_ENV; внешняя команда rc0. Это отдельный операторский deploy-файл, а не config публичного шва И7, где CR/LF запрещены; названного И-пункта с запретом этих форм deploy URL не установлено. Нельзя считать данные формы проверенными для включения станции.

ОСТАТОК: К-16 — укусил: команда двойного отказа выше rc0, результат вложенного процесса и изменения приведены выше; ловцы live/консультант, операторское восстановление. Других строк НЕ ЗАЩИЩАЕТ с ловцом adversary нет; sourceCanon не объявлен, архитектурный компонент предметом не объявлен.

## Исполненные двери

B = `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`; TMPDIR=/tmp/dev-harness-verify/adv254d/t, HOME=/tmp/dev-harness-verify/adv254d, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Тяжёлые прогоны — последовательно.

- `B --repo .` rc0 `CELLS 40 FAILURES 0`; `B --installation` rc0 `INSTALL_FILES 15 FAILURES 0`.
- `B --model` rc0 `CELLS 40 FAILURES 0`; `B --stabs` rc0 `STABS 39 ZHIVYH 0`, `LIVE_ORACLE_STABS 13 ZHIVYH 0`. Это модельные стабы, не live и не все production-мутанты.
- `B --catalog` rc0 `CELLS 40 STABS 39`; `B --sintaksis` rc0 `SYNTAX 0`; `python3 -B fixtures/workshop_project/stend_avto_254/context.py` rc0 `MISSING 0 EXTRA 0`.
- `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` rc0 `OK`; `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` rc0; `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` rc0 `ЗАЩИЩАЕТ 3`, `НЕ ЗАЩИЩАЕТ 4`. Первые вызовы двух последних без обязательных аргументов дали rc1 usage; затем выполнены правильные формы.
- Первый объединённый прогон был прерван после успешных repo и installation и частичного model; model и остальные двери затем выполнены отдельно до конца. `bash scripts/pre_judge.sh setup --repo "$PWD" --object 7498c3e5ae44008e331c659dc99f6818ef83dc53 --subject 254 --role adversary` rc0.

## Карта классов

К-01: чисто — setup и указанные двери; полный сдаточный лист отдельно не запускался.
К-02: ссылка — sourceCanon не объявлен; дельта и R-0924 выше.
К-03: ссылка — узкая дельта, предыдущие пересечения не повторялись.
К-04: н/п — зоны вне узкого вызова.
К-05: чисто — указанные исполняемые команды и правильные аргументы.
К-06: ссылка — отказы 1/127 и отсутствие команды исследованы в v3; в этом узком вызове не повторялись.
К-07: чисто — честный production и модель 40/40; отдельный контроль одиночной компенсации.
К-08: остаток — мутант preflight выжил, команда и сосед выше.
К-09: ссылка — полный перечень ветвей и атак предыдущего вызова, вне узкой дельты.
К-10: чисто — синтетическое происхождение и измеренные эффекты явно указаны.
К-11: ссылка — live oracle stabs 13/13, не сам живой стенд.
К-12: остаток — deploy URL выше, не тот же публичный config И7.
К-13: н/п — новые секреты не вводятся, attempt замерен на синтетических данных.
К-14: чисто — позитивный контроль и двойной/одиночный отказы выше.
К-15: чисто — stabs 39/39 и 13/13, в дополнение к отдельной production-мутации.
К-16: остаток — принятый владельцем двойной отказ, команда и ловцы выше.
К-17: н/п — продуктовый архитектурный компонент в контракте не объявлен.

## НЕ ПРОВЕРЕНО / что нужно для done

NOT_RUN: `B --live` (без окружения предусмотрен rc2 NEEDS_ENV; в этом вызове не запускался); установка/enable на станции; импорт upstream оператором; реальные Docker, PG, браузер, Caddy, доступность и восстановление после двойного отказа. До enable консультант и оператор должны согласовать обнаружение рассогласования и восстановление; для done необходимы предусмотренный live-прогон, приёмка и остальные суды по действующему процессу. Этот вердикт не закрывает нормативный gate.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary254d` rc0, полный вывод:

```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary254d	7498c3e5ae44008e331c659dc99f6818ef83dc53
```
