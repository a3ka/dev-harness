FAIL
OBJECT=8d37c09ea6cdcc15884eca607d58ca4d9ac68297

SUBJECT=154. Первый суд этой реализации; прежний порядок предмета. Модель судьи: openai-codex/gpt-6.1-terra, назначение adversary → advisor → @gpt-terra (`config/agent_models.json`). Судится неизменённый OBJECT; намеренные изменения только в отдельной копии с собственной `.git`. Результат относится к проверке, не является утверждением, что данная реализация уже нарушает mutex.

## К-08 — счёт вне mutex проходит проверку

**БЛОКИРУЕТ** `contracts/154-schet-vyzovov-kritika.md:37`, `fixtures/workshop_project/schet_vyzovov_154/probe.py:695`, `fixtures/workshop_project/odin_agent_140/probe.py:1393`, `scripts/zamok_predmeta.sh:1174`.

**ОБЯЗАТЕЛЬСТВО:** И-1: считать и добавлять START в одной предметной критической секции; позиция 3 требует отдельного основания. Источник входа — два одновременных штатных `--sudit` одного предмета при одном уже состоявшемся critic START. Ошибочный механизм — удаление существующей защиты именно вокруг вызова счётчика, а не произвольная отказная реализация.

**ОБХОД:** в одноразовом клоне непосредственно до `schet_kritika_154 spawn ...` вставить `mutexi_snyat_vse`, непосредственно после — `mutex_zajavit "$sv" || exit 1`. Это оставляет mutex остальных проверок и запись START, но производит счёт вне него, без повторного счёта после захвата. Для воспроизводимого расписания между счётом и повторным захватом дополнительно вставлен `sleep 2` (только при `WIDEN_RACE=1`; сам ложнозелёный прогон выполнялся без этой переменной). При двух одновременных входах оба видят одну историческую позицию и оба разрешают позицию 2; в журнале оказывается три START без санкции на позицию 3.

Наблюдение команды `python3 window.py` в отдельном клоне (код воспроизведения ниже): честная дверь — `rc 0`, `rc 1 ZAMOK_BROSHEN`, `critic-starts 2`; мутант при `WIDEN_RACE=1` — `rc 0`, `rc 0`, `critic-starts 3`. На том же мутанте без задержки `bash fixtures/workshop_project/schet_vyzovov_154/red_schet_vyzovov_154.sh` → rc 0, `CELLS=93 GREEN=93`; `W --family140` → rc 0, `FAMILY140_BASE=8768512a6aad43a7c9fb12f73872858e203250b7 rc=0 red=`, `FAMILY140_CANDIDATE rc=0 red=`. Семейная `b04` гоняет только architect, а не пару платных critic на границе позиции; изолированные миры grammar не испытывают общую секцию. Для сравнения полное удаление общего mutex было поймано `W --family140` rc 1, `red=b04-gonka-dva-protsessa`: это не ловит узкий перенос только счёта за mutex.

Закрывающее свойство: конкурентное предъявление платных START с одной оставшейся базовой позицией, проверяющее ровно одно разрешение и отсутствие непокрытого START, отличает существующую критическую секцию от переноса счёта за неё. Честный контроль остаётся зелёным.

### Воспроизведение

В отдельном клоне с HEAD=OBJECT сохранить следующий код как `window.py` и запустить `TMPDIR=<scratch> python3 window.py` из его корня (каталог scratch заранее создать). Код меняет только скрипт клона и восстанавливает его в `finally`; mutation+sleep используются только для воспроизводимого конкурентного расписания.

```python
import os, sys, subprocess, tempfile, json
from pathlib import Path
sys.path.insert(0, str(Path('fixtures/workshop_project/schet_vyzovov_154').resolve()))
import probe
p = Path('scripts/zamok_predmeta.sh'); orig = p.read_text()
a = '        schet_kritika_154 spawn "$sv" "$obj" "$SOST" "$REPO" || b154=$?'
assert orig.count(a) == 1
m = ('        mutexi_snyat_vse\n' + a +
     '\n        [ "${WIDEN_RACE:-0}" != 1 ] || sleep 2\n'
     '        mutex_zajavit "$sv" || exit 1')
def race(label, widen):
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        repo, state, journals, event, ledger, _ = probe.world(
            base, 1, ['FAIL'], False, False, '', 'spawn', 'race')
        scripts = probe.prepare_scripts(base, 'repo')
        cmd = ['bash', str(scripts/'zamok_predmeta.sh'), '--sudit',
               '--sostojanie', str(state), '--zhurnaly', str(journals),
               '--repo', str(repo), str(event)]
        ps = [subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
              text=True, env={**os.environ, 'WIDEN_RACE': str(widen)}) for _ in range(2)]
        for proc in ps:
            out, err = proc.communicate(timeout=180)
            print(label, 'rc', proc.returncode, out.strip(), err.strip())
        rows = [json.loads(x) for x in ledger.read_text().splitlines()]
        print(label, 'critic-starts', sum(r.get('t') == 'START' and
              r.get('rol') in ('critic', 'critic-sol') for r in rows))
try:
    race('honest', 0)
    p.write_text(orig.replace(a, m, 1)); race('unlocked-counter', 1)
    for mode in ('', '--family140'):
        cmd = ['bash', 'fixtures/workshop_project/schet_vyzovov_154/red_schet_vyzovov_154.sh']
        r = subprocess.run(cmd + ([mode] if mode else []), text=True, capture_output=True)
        print('MUTANT', mode or 'default', 'rc', r.returncode, r.stdout, r.stderr)
finally:
    p.write_text(orig)
```

## Отдельные мутации

Адресные клетки исполнялись через `probe.run_case(case, 'repo')` на реальной изменённой копии скрипта; CAUGHT означает наблюдаемое расхождение клетки, не rc всей батареи.

- `if pos <= 2` → `<= 3`: `third-needs-sanction-door` CAUGHT (ожидался KAP, rc 0).
- Пустой ledger: нейтрализованы оба отказа `verdicts and not starts` и `freeze and count == 0`: `contradictory-ledger` CAUGHT (ожидался отказ, rc 0, tag/registry изменились); честная соседняя `boundary-spawn-0` GREEN. Отключение только первого отказа выжило в этой клетке, поскольку второй независимо отказывает; это не доказательство обхода полного условия.
- Игнорировать проверку полей ARBITRAZH: `arbitrazh-bityj` CAUGHT (вместо `SCHET_NEIZVESTEN` — `KAP_VYZOVOV_KRITIKA`).
- Сопоставлять санкцию только по номеру, игнорируя OBJECT: `spawn-pos4-sanktsija-drugoj-object` CAUGHT (вместо KAP rc 0).
- Предпочитать неиспользованное owner-разрешение фактически выбранному источнику: `attribution-spawn-unused-owner-no-reclassification` CAUGHT (вместо KAP rc 0).
- Константа лимита consultant 2→3: `attribution-spawn-third-refused` CAUGHT (вместо KAP rc 0).
- Отключить `proof_ok`: `sanction-requires-receipt` CAUGHT (вместо отказа rc 0), соседняя законная `spawn-pos4-sanktsija-tot-zhe` GREEN.
- Подменить счётчик немедленным rc 1 или 127: обе мутации пойманы `boundary-spawn-0` и `third-needs-sanction-door`: отказ и отсутствие инструмента не приняты за содержательный результат.
- Удалить общий mutex: W rc 0, но `W --family140` rc 1 (`b04-gonka-dva-protsessa`); узкая мутация только счёта описана в блоке выше.

## Карта классов

- К-01: н/п — суд реализации, не формы контракта.
- К-02: н/п — sourceCanon проекта не объявлен; проверены И-1 и поддерживаемый конкурентный вызов.
- К-03: вход — пересечение 140; `--family140` различает полное удаление mutex, но не перенос счёта.
- К-04: н/п — зоны раздачи не предмет этой мутации.
- К-05: вход — таблица приёмки контракта и команды W.
- К-06: вход — rc 1 и rc 127 счётчика, оба пойманы адресной клеткой.
- К-07: вход — честный конкурентный контроль: один rc 0, другой rc 1, всего два START.
- К-08: блок — счёт вне mutex проходит W и семейный барьер.
- К-09: вход — ARBITRAZH, пустой ledger, OBJECT и реально использованное основание, перечисленные выше.
- К-10: вход — снимки tag и registry в `contradictory-ledger`, оба изменились на мутанте и клетка покраснела.
- К-11: вход — `probe.py:695-790`, ожидание до вызова CLI и снимки эффектов.
- К-12: вход — committed proof; мутация `proof_ok` поймана адресной клеткой.
- К-13: н/п — обработка секретов не предмет.
- К-14: вход — положительные соседние клетки для отключения proof и обоих отказов пустого ledger остаются GREEN.
- К-15: вход — `CELLS=93 GREEN=93` на мутанте и точные rc семейного сравнения выше.
- К-16: вход — риск денег и граница модели угроз `contracts/154-schet-vyzovov-kritika.md:205-218`.
- К-17: н/п — предмет не вводит проектную архитектурную модель 188.

Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary в контракте 154 нет; остатки назначены другим ролям/аудиту.

## Дополнительные режимы узкого мутанта

Без задержки: W --domain rc 0, CELLS=219 GREEN=219; W --live rc 0, CELLS=15 GREEN=15; W --stabs rc 0, SVJAZI=51 CAUGHT=51 LIVE=0. Зелёный --stabs судит адресные подмены модельной вставки и не доказывает защищённость установленного расположения счёта относительно mutex.

Аргументы/read-only: независимый toy-мир с одним START, сравнение полного дерева state до/после: `--object <40hex> --schet-kritika ...` rc 0 и `--schet-kritika ... --object <40hex>` rc 0, state unchanged; дверь `--object --repo <worker> 001 wip/001/architect` rc 0, выдала 40-hex OBJECT, state unchanged.

Инструмент мимо PATH: `.adv154-path.py` (временный PATH из обычных бинарников, кроме jq), rc 0; обе клетки `boundary-spawn-0` и `third-needs-sanction-door` CAUGHT: actual rc 2 `NOT_IMPLEMENTED: нет jq`, не предметный отказ и не успех.

## Сырые rc с OBJECT

`W` — bash fixtures/workshop_project/schet_vyzovov_154/red_schet_vyzovov_154.sh. В одной последовательной серии: W rc 0 (93/93); W --domain rc 0 (219/219); W --live rc 0 (15/15); W --model rc 0 (96/96); W --domain-model rc 0 (223/223); W --grammar rc 0 (GRAMMAR=1000 CELLS=2000 GREEN=2000); W --stabs rc 0 (SVJAZI=51 CAUGHT=51 LIVE=0). W --family140 rc 1: `FAMILY140_MEASUREMENT_UNKNOWN: command rc=128: ... gitw ls-remote` — отказ измерения среды, не свидетельство дефекта предмета. В отдельном клоне семейное сравнение для узкого мутанта успешно получило независимый main и дало rc 0; для общего удаления mutex — rc 1 с адресной красной b04.

Позитивный контроль `python3 fixtures/workshop_project/schet_vyzovov_154/installed_control.py` rc 0: repo 93/93, domain 219/219, live 15/15, grammar 2000/2000. `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --stabs` rc 0, SUBJEKT_SVJAZI 159. `bash scripts/verify_antiplacebo.sh --scope freeze_contract` rc 0, 15/15 красных повторов и зелёные контроли. Вся серия шла последовательно; antiplacebo не пересекался с другим antiplacebo.
