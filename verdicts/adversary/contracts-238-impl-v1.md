FAIL
OBJECT=463d101469b838f643ce3a1e5fa795524dc5a549
СУД: repo=dev-harness; предмет=238; фаза=реализация; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv238a; SHA=463d101469b838f643ce3a1e5fa795524dc5a549; предыдущий=verdicts/critic/contracts-238-v1.md (accept, фаза контракта); исключение=нет

## Область и среда

Дельта 9189f2a0d..463d10146: `scripts/land_agent.sh`, лист сдачи, реестры CI и сгенерированный workflow. sourceCanon не объявлен, архитектура 188 не объявлена. Своё дерево `wip/238/adversary`, до суда HEAD=OBJECT. `bash scripts/pre_judge.sh setup --repo <своя-копия> --object 463d101469b838f643ce3a1e5fa795524dc5a549 --subject 238 --role adversary` → rc 0, `JUDGE_BRANCH=wip/238/adversary`. Воспроизведения в отдельном SSH-клоне внутри копии, detached OBJECT; origin/main присутствует. Никаких изменений production и тестов в сдаваемом дереве.

## Блоки

### К-10: БЛОКИРУЕТ — подмена author merge-коммита через окружение

ОБЯЗАТЕЛЬСТВО: контракт `contracts/238-land-generated.md`, И4: merge-коммит identity оркестратора. `scripts/land_agent.sh` задаёт `git -c user.name/user.email`, но наследуемые `GIT_AUTHOR_NAME` и `GIT_AUTHOR_EMAIL` имеют более высокий приоритет Git; последующая проверка проверяет только committer.

СОСТОЯНИЕ: реальный мир `generated-only` из `probe.py`, нормальные веточные коммиты и единственный generated-конфликт; после подготовки мира в окружение вызова двери добавлены `GIT_AUTHOR_NAME=intruder`, `GIT_AUTHOR_EMAIL=intruder@example.com`. Это допустимый вход вызова CLI, не изменение генератора или хука.

КОМАНДА: из одноразового клона OBJECT запустить приведённую ниже общую воспроизводящую программу `python3 -B attack.py identity`. НАБЛЮДЕНИЕ: rc двери 0, `LANDED`, identity `intruder|intruder@example.com|orchestrator|orchestrator@dev-harness.local`; `w.judge(...)` вернул `['merge-identity']`. Обещано одинаковое авторство и коммиттер оркестратора, а не только коммиттер. Класс причины: непринудительная identity при наследовании Git-окружения. Закрывающее свойство: оба поля identity на merge не зависят от переменных вызывающего.

### К-10: БЛОКИРУЕТ — санкции входят во второй абзац следа

ОБЯЗАТЕЛЬСТВО: И4 и задание: отдельный ВТОРОЙ абзац — точные байты `LG_GENERATED_TRACE`, санкции после следа. `scripts/land_agent.sh` при сборке `msg_generated` печатает след с одним переводом строки и сразу `cat` санкций, без разделяющей пустой строки.

СОСТОЯНИЕ: настоящий `generated-sanctions` из `probe.py`, исходные строки санкций есть в теле веточного коммита, честная generated-резолюция. КОМАНДА: приведённая ниже программа `python3 -B attack.py paragraph`. НАБЛЮДЕНИЕ: rc двери 0 и LANDED; разбор `message.split('\\n\\n')` дал два абзаца, второй равен `LAND-GENERATED: .github/workflows/ci.yml; gen_ci_steps.sh --write; gen_ci_steps.sh --check rc=0\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: fixture-only exact bytes\nALLOW-ARTIFACT-DELETE: fixture-only exact bytes`; `second==TRACE: False`. При этом `w.judge('generated-sanctions', p)` вернул `[]`: батарея сравнивает только первую строку второго абзаца и отдельно наличие санкций. Класс причины: граница абзаца, а не потеря текста санкций. Закрывающее свойство: точное равенство второго абзаца следу при непустых санкциях.

Обе пробы воспроизводятся в клоне OBJECT (создать `attack.py` внутри клона; `mkdir -p .lg-scratch`; затем команды выше):

```python
import importlib.util, os, sys, tempfile
from pathlib import Path
repo = Path.cwd()
spec = importlib.util.spec_from_file_location('probe', repo/'fixtures/workshop_project/land_generated_238/probe.py')
probe = importlib.util.module_from_spec(spec); spec.loader.exec_module(probe)
env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', LC_ALL='C')
case = 'generated-only' if sys.argv[1] == 'identity' else 'generated-sanctions'
with tempfile.TemporaryDirectory(dir=repo/'.lg-scratch') as t:
    w = probe.World(Path(t)/'world', probe.sources(repo), case, env)
    if sys.argv[1] == 'identity':
        w.env.update(GIT_AUTHOR_NAME='intruder', GIT_AUTHOR_EMAIL='intruder@example.com')
    p = w.execute()
    print('subject rc:', p.returncode, 'stdout:', p.stdout.decode(), 'stderr:', p.stderr.decode())
    print('identity:', probe.git(w.root, w.env, 'show', '-s', '--format=%an|%ae|%cn|%ce', 'HEAD'))
    msg = probe.git(w.root, w.env, 'show', '-s', '--format=%B', 'HEAD')
    print('paragraphs:', repr(msg.split('\n\n')))
    print('second==TRACE:', msg.split('\n\n')[1] == probe.TRACE)
    print('judge:', w.judge(case, p))
```

## Результаты дверей и контрольных дефектов

Все тяжёлые двери по очереди, `TMPDIR` внутри копии. `check_sdacha.sh . contracts/238-land-generated.md --run` при `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400` и настоящем shellcheck → rc 0, `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`.

`B=fixtures/workshop_project/land_generated_238/red_land_generated_238.sh`: `bash $B --repo .` → rc 0, `КЛЕТКИ 15 КРАСНЫХ 0`; `--model` → rc 0, `КЛЕТКИ 15 КРАСНЫХ 0` (положительный контроль); `--stabs` → rc 0, `МУТАЦИИ 7 ЖИВЫХ 0`; `--catalog` → rc 0, `КЛЕТКИ 15 МУТАЦИИ 7 СВЯЗИ 11`; `--sintaksis` с настоящим shellcheck → rc 0; `python3 -B fixtures/workshop_project/land_generated_238/context.py` → rc 0, `ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73`. В `--repo` обе клетки `generated-sanctions` и `future-refs` зелёные; последняя добавляет настоящие теги `frozen/contracts/238/99` и `frozen/contracts/997/1`. Отдельное сравнение с равной датой не проводилось.

`bash fixtures/land_agent/red_knopka_github_069.sh` → rc 0, `красных предъявлено 2 из 2, зелёных контролей 1 из 1`; `bash fixtures/land_agent/red_push_net_avtopusha.sh` → rc 0; `bash scripts/verify_antiplacebo.sh . --scope land_agent` → rc 0, `барьеров: 1 · фикстур: 9 · предъявлено красным повторным прогоном: 9`. Первые две батареи жёстко вызывают `mktemp -d /tmp/red…`; для изоляции подставлялась только обёртка mktemp, перенаправляющая эти два шаблона внутрь `TMPDIR`; Git и предмет не подменялись.

Независимые мутации production в одноразовых копиях, испытанные `probe.suite(candidate)` по всем 15 клеткам: любой конфликтующий путь вместо белого списка — красны mixed-conflict, registry-conflict, branch-list, write-fails, check-fails; пропуск --check — красны check-fails и проверки порядка; пропуск веточной проверки дрейфа — красна manual-generated; пропуск abort — красны все шесть конфликтных отказов; отсутствие разделителя перед следом — красны generated-only и ещё четыре положительные клетки. Обычные clean-merge/identity/sanctions/frozen на всех этих мутациях зелёные. Подмена восстановления оболочки с main на tip, с сохранённой регенерацией, дала `red {}`: данный честный мир имеет одинаковые оболочки; это не мутация конечного результата на theirs и не свидетельство нарушения при отсутствии ручных правок оболочки.

`LG_GENERATED_PATH` заменён в копии на `${LG_GENERATED_PATH:-.github/workflows/ci.yml}`: 15 клеток зелёные, `red {}` — батарея очищает `GIT_*`, но не подставляет LG_GENERATED_PATH. ОСТАТОК К-08: проверка не различает управление константой через ENV при стандартном окружении. Для вывода о конкретной ошибочной резолюции нужен отдельный достигнутый вход; эта мутация не доказывает дефекта честного production и не составляет блока самостоятельно.

Контроль отказа инструмента и пустоты: в копии production заменён на `exit 127`, затем `exit 1`, а также поток списка unmerged заменён на пустой; `probe.suite(..., cases=('generated-only','mixed-conflict','clean-merge'))` → rc 0 программы испытания, красные клетки: для exit 127 и exit 1 все три; для пустоты только generated-only, с `NO_UNMERGED_PATHS`, а mixed-conflict и clean-merge зелёные. Источник проверки предметного rc и наличия вывода тем самым различает отказ от честного положительного сценария. Отдельная атака на отсутствие исполняемого инструмента через PATH не проводилась.

## Остатки и советы

Контрактные `НЕ ЗАЩИЩАЕТ`: вредоносный генератор/хук и полномочная правка main — явно вне предмета; новые generated-файлы и неполное покрытие static-оболочки — вне предмета; origin/GitHub, kill -9 и конкуренция — эксплуатационная граница; legacy post-merge frozen — существующий reviewer. Для этих пунктов ловец adversary не назван, поэтому обязательных `ОСТАТОК: К-NN — укусил|не укусил` по строкам с ловцом adversary нет. К-08 выше — выявленный остаток теста в очередь architect. Устранить оба production-блока и добавить адресные проверки на spoof author и точные байты второго абзаца при санкциях; проверить ENV-источник списка отдельно.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, 11 дверей и 17/17.
К-02: н/п — sourceCanon не объявлен; задача station Git, иной sourceCanon не предъявлен.
К-03: чисто — --repo rc 0, ordinary frozen и sanctions клетки зелёные; legacy rollback не расширен.
К-04: чисто — область дельты: implementer land_agent, architect SDACHA, orchestrator registry и ci.yml.
К-05: чисто — --repo, --model, --stabs, --catalog, --sintaksis и context rc 0.
К-06: чисто — контроль exit 127 и exit 1 краснит положительные и смешанную клетки.
К-07: чисто — --model rc 0, 15/0; --repo rc 0, 15/0.
К-08: чисто — независимые мутации check/drift/abort/list различены; ENV-list остаток описан выше.
К-09: н/п — исчерпывающий перебор всех Git-форм входа не проведён.
К-10: блок — spoof author и второй абзац со строками санкций.
К-11: чисто — probe.py хранит before, индекс и expected_ci до execute; commit-hook свидетель вызовов.
К-12: чисто — настоящий Git и gen_ci_steps, независимая проверка канонических байтов и --check в --repo rc 0.
К-13: н/п — секреты и сетевой протокол не предмет.
К-14: чисто — equivalent-registry и clean-merge в --repo rc 0.
К-15: чисто — catalog rc 0: 15/7/11, context rc 0: 128/73.
К-16: чисто — контракт называет безопасность main и границы НЕ ЗАЩИЩАЕТ.
К-17: н/п — архитектурная модель 188 не объявлена для station Git.
