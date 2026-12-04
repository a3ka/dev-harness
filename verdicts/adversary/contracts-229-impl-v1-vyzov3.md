accept
OBJECT=c353d45fd8642984c36fc973cbbc840c1011a5ae
СУД: репо=dev-harness; предмет=229; фаза=impl-v1; роль=adversary; вызов=3 (повтор после obryv_bez_verdikta); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv229d; предыдущий=ESCALATE среды.

Копия суда: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t9914d120a/m`; ветка `wip/229/adversary`; исходный HEAD = OBJECT. Это scoped-повтор Adv229b: источник привязок — `source.json`, мутации — код `STAB_MUTACII`, не проза. `bash scripts/pre_judge.sh setup --repo "$PWD" --object c353d45fd8642984c36fc973cbbc840c1011a5ae --subject 229 --role adversary` → rc 0. `git diff 225bb93684beb9ee5005b14edab7522d502da296 HEAD` — один `probe.py`, +39/−1; `git diff --stat 9e7120a6b HEAD -- scripts config harness.project.json roles .omp` → rc 0, пусто. Frozen 229/1 совпадает с контрактом HEAD; sourceCanon не объявлен, архитектура 188 — н/п. В НЕ ЗАЩИЩАЕТ нет остатка с ловцом adversary.

## Атаки и контроли

Команды ниже выполнялись последовательно с `TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1`; проверяемый кандидат на диске не менялся. Для компактности адресные эксперименты запускались `python3 tmp/j/attack.py MODE`; полный код эксперимента приведён ниже.

1. **Identity Adv229b**, `MODE=identity`, исходный полный `kejsy()`, штатные семь привязок, шесть функций заменены в памяти на `lambda text: text`: rc 1; `SUBJEKT_TOZHDESTVO 7 POJMANO 0`, семь отдельных `STAB_ZHIV` на g01/g06/s04/g04/s14/r16/r17, `SUBJEKT_SVJAZI 7`, `IDENTITY_LAYER_RC 1`. Прежняя ложная поимка идентичной двери не воспроизвелась.
2. **Шесть настоящих стабов**, `MODE=real`: rc 0, семь честных клеток `ok`, `SUBJEKT_TOZHDESTVO 7 POJMANO 0`, семь своих `SUBJEKT STAB ... KRASEN`, `SUBJEKT_SVJAZI 7`. `MODE=reasons` с теми же реальными мутациями и тремя настоящими соседями во временной копии → rc 0: s05/g01 и s06/g06 — отсутствует ожидаемая деталь BITYJ_VHOD; s07/s04 — OBJECT_RASHODITSJA вместо BITYJ_VHOD; s23/g04 — `rc-пусто: rc 0 ≠ 1`; s25/s14 — NE_IZOLIROVAN вместо BITYJ_VHOD; s92/r16 и r17 — `rc 0 ≠ 1`, нет именованного отказа, изменено состояние. Самоконтроль честной копии не скрыл настоящие поимки.
3. **Соседний неправильный ответ**, `MODE=neighbor`: циклическая замена каждой из шести функций следующей при неизменных собственных привязках → rc 1, `SUBJEKT_TOZHDESTVO 7 POJMANO 0`, все семь `STAB_ZHIV`, `SUBJEKT_SVJAZI 7`. Поимка не засчитывается просто за наличие любой другой мутации.
4. **Отказ инструмента**, `MODE=helper`: перехват только копирования `scripts/judges_policy.py`, вместо копии `raise SystemExit(127)`, остальные копии настоящие. rc 2, `SUBJEKT_TOZHDESTVO g01-prefiks-kollizija POJMAN: ... judges.policy: POLICY_INVALID; вердикт недействителен ...`, `ORACLE_TAMPERED: тождественная копия субъекта поймана ... отказ среды не поимка`; ни один стаб не объявлен пойманным. Это отказ helper, не проверка всех подмен PATH.
5. **Пустая матрица**, `MODE=empty`: K, мутации и привязки пусты → rc 2, `SUBJEKT_TOZHDESTVO 0 POJMANO 0`, `SUBJEKT_SVJAZI 0`, `ORACLE_TAMPERED: пустая матрица связей субъекта`.
6. **ОСТАТОК / СОВЕТ architect, ловец reviewer: аварийная дверь вне POLICY_INVALID**, `MODE=crash`: все шесть функций заменить на `lambda text: '#!/bin/bash\nexit 127\n'`, реальные семь привязок и их семь клеток. rc 0, `SUBJEKT_TOZHDESTVO 7 POJMANO 0`, семь `SUBJEKT STAB ... KRASEN`, `SUBJEKT_SVJAZI 7`, `CRASH_LAYER_RC 0`. `probe.py:2608-2617` исключает лишь POLICY_INVALID, другие несоответствия считает поимкой. Это доказанная слабость проверки, но не доказанный сбой настоящих шести мутаций или production и не доказанное нарушение обязанности 229 в проверенном кандидате: искусственно добавленное аварийное тело не является заменой существующей предметной операции. При `testFinding=residual` (config/judges-policy.json, Г-5 контракта) направить architect; содержательную классификацию проверяет reviewer. Свойство ремонта: инструментальный аварийный отказ не выдаётся за предметную поимку, при сохранении семи настоящих поимок. Это не основание блокировать узкий повтор.
7. **Положительные контроли**, последовательно: `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --stabs` → rc 0, `MODEL_KLETKI 244 KRASNYH 0`, `SVJAZI 212`, `MODEL_ZHIVYH 0`, `SUBJEKT_TOZHDESTVO 147 POJMANO 0`, `SUBJEKT_SVJAZI 212`; `python3 fixtures/workshop_project/odin_agent_140/probe.py --model` → rc 0, `MODEL_KLETKI 244 KRASNYH 0`; `bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --catalog` → rc 0, `KLETKI 136 STABY 39 SVJAZI 52`; `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → rc 0, `KLETKI 245 KRASNYH 0`. Каталог 229 не заменяет прогон всех его клеток.

### Воспроизведение адресных экспериментов

Сохранить следующий текст во временный `tmp/j/attack.py` своей копии; `MODE` — аргумент команд пунктов 1–6. Эксперимент `identity` использует полный набор K, прочие — только семь адресных клеток. Ничего из этого скрипта не меняет кандидат.

```python
import importlib.util, json, pathlib, sys, shutil
p=pathlib.Path('fixtures/workshop_project/odin_agent_140/probe.py').resolve()
s=importlib.util.spec_from_file_location('p140',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
names=('s05-subjekt-bez-jakorja','s06-pin-bez-jakorja','s07-object-fabricuet','s23-pustota-prohodit','s25-bez-pin-rashozhdenija','s92-override-polnaja-grammatika')
b=json.loads((p.parent/'source.json').read_text())['stab_vhod']; binds={n:b[n] for n in names}
all_k=m.kejsy(); K={k:all_k[k] for v in binds.values() for k in v}
mode=sys.argv[1]
if mode=='identity':
    m.STAB_MUTACII={n:(lambda text:text) for n in names}; K=all_k
elif mode=='crash':
    m.STAB_MUTACII={n:(lambda text:'#!/bin/bash\nexit 127\n') for n in names}
elif mode=='neighbor':
    orig=m.STAB_MUTACII.copy(); m.STAB_MUTACII={n:orig[names[(i+1)%len(names)]] for i,n in enumerate(names)}
elif mode=='helper':
    orig=shutil.copyfile
    def copy(src,dst,*args,**kwargs):
        if str(src).endswith('/scripts/judges_policy.py'):
            pathlib.Path(dst).write_text('raise SystemExit(127)\n'); return dst
        return orig(src,dst,*args,**kwargs)
    m.shutil.copyfile=copy; m.STAB_MUTACII={n:m.STAB_MUTACII[n] for n in names}
elif mode=='empty':
    m.STAB_MUTACII={}; binds={}; K={}
else:
    m.STAB_MUTACII={n:m.STAB_MUTACII[n] for n in names}
if mode=='reasons':
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        root=pathlib.Path(t)
        for rel in ('scripts/judges_policy.py','scripts/profile_resolver.sh','config/judges-policy.json'):
            dest=root/rel; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(m.REEPOR/rel,dest)
        text=m.SUBJEKT_DVERI.read_text()
        for n in names:
            dest=root/'scripts'/('mutant-'+n+'.sh'); dest.write_text(m.STAB_MUTACII[n](text)); dest.chmod(0o755)
            for key in binds[n]: print('REASON', n, key, repr(m.progon(dest,key,K[key]['run'])))
    raise SystemExit(0)
rc=m.sloj_subjekta(K,binds); print(mode.upper()+'_LAYER_RC',rc); raise SystemExit(rc)
```

## Границы

Станционный контроль в копии под `/zones/` согласно контракту 140 не запускал. Оркестратор предъявил положительный контроль того же OBJECT в дереве без `/zones/`: `bash fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh` → rc 0, `PROB VSEGO 45 KRASNYH 0`; мной не проверен. Живой rollout, фактическая модель и независимость по трейсу не проверены; модель-факт устанавливает оркестратор. Полный прежний суд production не повторялся; все варианты внешних инструментов и согласованная подмена источников одним uid не исследовались.
