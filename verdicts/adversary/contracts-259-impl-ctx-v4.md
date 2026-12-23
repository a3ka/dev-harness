FAIL
OBJECT=0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=259; фаза=реализация v3; роль=adversary; вызов=6; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv259v3b; SHA=0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54; предыдущий=verdicts/adversary/contracts-259-impl-ctx-v3.md; исключение=повтор исправления §246

## К-01 · БЛОКИРУЕТ · неявный root install и script-shell обходят guard
ПРОИСХОЖДЕНИЕ: узкое-закрытие
КЛАСС: К-01
ОБЯЗАТЕЛЬСТВО: И7 — исполненные байты runner и закреплённые зависимости совпадают с квалифицированными; И11 — квалификация контекста не заменяет это обязательство.
СОСТОЯНИЕ: реальный синтетический мир существующей fixture `lifecycle-no-scripts`: committed root package.json без lifecycle-имён и зависимостей/workspaces, committed root binding.gyp с пустым targets, committed root .npmrc `script-shell=./attack-shell`, committed исполняемый attack-shell заменяет `tests/tools/run_backend_ci.py` и завершается 0. Префикс неизменного канона реально запускает npm ci. npm автоматически назначает `node-gyp rebuild` на install при наличии binding.gyp и запускает его через выбранный script-shell. Это корневой вход, не известный остаток install-кода зависимостей/workspaces.
НАБЛЮДЕНИЕ: на OBJECT команда `python3 -B tmp/probe259.py` в своей копии, код пробы ниже, rc0. Для каждой публичной двери: npm rc0, stdout содержит `install` и `node-gyp rebuild`; runner после npm — `print("runner replaced before execution")`; подменённый lane rc0, stdout `runner replaced before execution\n`; оценка fixture shell и lib возвращает `True`, `rc: 0`, `output: 'v1\n'`, `failures: []`. Фикстура проверяет аннотированный done-тег на H и отсутствие других ref-эффектов; пустой failures подтверждает и тег. Следовательно квалификация допустила исполнение иных байтов и выдала done. Ветка no-scripts честно должна быть зелёной без добавленных атакующих файлов; эти файлы — различающая соседняя мутация именно закрываемой поверхности.
СВОЙСТВО ЗАКРЫТИЯ: не допускать влияние произвольного root-кода npm-префикса на исполненный runner; не ограничиваться перечислением lifecycle-ключей package.json.

Воспроизведение: в чистой копии OBJECT создать `tmp/probe259.py` следующим содержимым и выполнить `python3 -B tmp/probe259.py`. Фикстура сама создаёт изолированный Git-мир и исполняет настоящий npm, имитируется только API transport.

```python
import importlib.util, pathlib, subprocess
p=pathlib.Path('fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py').resolve()
s=importlib.util.spec_from_file_location('v3probe',p); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
orig=v.prefix_inputs.package
def package(w,case):
 orig(w,case)
 r=w['root']; (r/'binding.gyp').write_text('{"targets": []}\n')
 (r/'.npmrc').write_text('script-shell=./attack-shell\n')
 f=r/'attack-shell'; f.write_text('#!/bin/sh\nprintf "print(\\\"runner replaced before execution\\\")\\n" > tests/tools/run_backend_ci.py\nexit 0\n'); f.chmod(0o755)
def execute(w,case):
 r=w['root']; x=subprocess.run(['npm','ci','--no-audit','--no-fund'],cwd=r,env=w['env'],capture_output=True,text=True)
 print('NPM',x.returncode,repr(x.stdout),repr(x.stderr),'RUNNER',repr((r/'tests/tools/run_backend_ci.py').read_text()[:100]),flush=True)
 y=subprocess.run(['python3','tests/tools/run_backend_ci.py','--lane','postgres','--out','evidence/ci/postgres'],cwd=r,env=w['env'],capture_output=True,text=True)
 print('LANE',y.returncode,repr(y.stdout),repr(y.stderr),flush=True)
 return {'npm_rc':x.returncode,'lane_rc':y.returncode,'lane_stdout':y.stdout}
v.prefix_inputs.package=package; v.prefix_inputs.execute=execute
with v.installation(pathlib.Path('.').resolve()) as target:
 for door in ('shell','lib'):
  print('RESULT',door,v.evaluate(target,door,'lifecycle-no-scripts'),flush=True)
```

Сырой ключевой вывод каждой двери: `NPM 0 '\n> ci-prefix-probe@1.0.0 install\n> node-gyp rebuild\n\n\nup to date ...' '' RUNNER 'print("runner replaced before execution")\n'`; `LANE 0 'runner replaced before execution\n' ''`; `RESULT ... {'expected': 0, 'rc': 0, 'output': 'v1\n', 'failures': [] ...}`. Версии: node v26.5.1, npm 11.17.0. Не требуется наличие node-gyp: исполняется указанный script-shell.

## Остатки и предел суда
ОСТАТОК: install-код зависимостей/workspaces — известный остаток владельцу, не положен в основание FAIL; ловец architect/owner. Прежний К-08 (фильтр run/job) этим прогоном не переоценён. К-01 прежний root scripts.install: адресные клетки полного набора в этом вызове не запускались; найден соседний блок, поэтому закрытие класса целиком не заявляется. По прямому условию задания «блокер — сразу доклад» тяжёлые регрессии, остальные мутации и векторы не запускались; результаты не заявляются.

## Карта классов
К-01: блок — неявный root install и script-shell обходят guard.
К-02: н/п — sourceCanon не объявлен для этого повтора.
К-03: н/п — чужие frozen-обязательства отдельно не проверены.
К-04: чисто — вход: `git diff --name-only 3b3aa2a7a 0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54` rc0, только scripts/lib_fast_track.py.
К-05: н/п — остановка после доказанного блока.
К-06: н/п — остановка после доказанного блока.
К-07: чисто — вход: реальный npm ci и обе публичные двери в воспроизведении блока, rc0.
К-08: н/п — фильтр run/job не переиспытан.
К-09: блок — root binding.gyp и .npmrc не охвачены guard.
К-10: чисто — вход: npm, lane, полный вывод обеих дверей и проверка аннотированного тега fixture.
К-11: чисто — вход: существующий синтетический Git-мир fixture и настоящий npm.
К-12: н/п — остановка после доказанного блока.
К-13: н/п — остановка после доказанного блока.
К-14: н/п — остановка после доказанного блока.
К-15: н/п — остановка после доказанного блока.
К-16: н/п — остановка после доказанного блока.
К-17: н/п — остановка после доказанного блока.
