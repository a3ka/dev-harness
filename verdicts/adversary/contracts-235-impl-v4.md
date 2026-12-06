accept
OBJECT=d2e04492888fa6cab414e7919335be78535aa7b1
СУД: repo=dev-harness; предмет=235; фаза=реализация (frozen-hold/contracts/235/2); роль=adversary; вызов=4 (узкий, R-0559); сессия=Adv235j; модель-план=config/agent_models.json; SHA=d2e04492888fa6cab414e7919335be78535aa7b1

Суд ограничен исполнением арбитража Arb235a, не повтором остальных поверхностей. Модель среды: openai-codex/gpt-6.1-terra; сверка фактического трейса и независимости — оркестратору. `judges.policy.station.testFinding=residual`. Блокирующего нарушения в проверенном срезе не обнаружено.

## Объект, границы и воспроизведение

`git fetch origin wip/235/architect-w2`, `git switch -C wip/235/adversary d2e04492888fa6cab414e7919335be78535aa7b1`, `git rev-parse origin/wip/235/architect-w2` — rc 0, тот же SHA. `bash scripts/pre_judge.sh setup --repo "$PWD" --object d2e04492888fa6cab414e7919335be78535aa7b1 --subject 235 --role adversary` — rc 0, JUDGE_SCRATCH=`$PWD/tmp/j`.

Прочитаны арбитраж `contracts-235-impl-vyzov3.md`, прежний вердикт adversary v3 и дельта `git diff 6a160e576 d2e044928 -- scripts/lib_closed_subject.sh fixtures/workshop_project/zakryt_spawn_235/ fixtures/workshop_project/kesh_karty_239/`. Зона 235 допускает `scripts/lib_closed_subject.sh` для implementer и семейство 235 для architect. `git diff --exit-code 6a160e576 d2e044928 -- scripts/check_closed_subject.sh scripts/make_task.sh scripts/spawn_agent.sh scripts/pre_judge.sh scripts/connect_project.sh .omp/extensions/spawn-guard.ts contracts/235-zakryt-spawn.md` — rc 0. В общем scripts diff также есть `scripts/lib_klass_nahodki.py` и `scripts/zamok_predmeta.sh` из изменения 239 (commit 767d51607), не отнесены к реализации symlink-среза 235; совместимость 239 испытана отдельно, не даётся широкая оценка 239.

## Прямая атака реальной двери

`python3 -B "$PWD/tmp/j/race.py"` — rc 0. Одноразовые Git-миры под scratch: стандартный и `.harness/registry/`; лист-ссылка на внутреннюю цель из 400000 строк `999\tfiller` и последней `118\tclosed-by-owner` (в open-control последняя отсутствует); настоящая немодифицированная дверь `bash scripts/check_closed_subject.sh --repo <мир> --subject 118`. Родитель через 0.4 секунды удаляет ссылку, заменяет каталогом, перенаправляет её на другой внутренний файл либо атомарно заменяет цель; контроли без изменения. Сырой результат для обоих путей одинаков:

```text
closed    rc=1 stdout='' stderr='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner\n'
open      rc=0 stdout='' stderr=''
delete    rc=1 stdout='' stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n'
directory rc=1 stdout='' stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n'
retarget  rc=1 stdout='' stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n'
rewrite   rc=1 stdout='' stderr='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner\n'
```

Перезапись в этом замере — замена цели через rename с сохранением открытого дескриптора, не утверждение о всех вариантах конкурентной записи. Это внешнее временное измерение без инструментирования, а адресные race-клетки ниже отдельно синхронизируют момент после list_sheet.

ОСТАТОК: К-08 — не укусил: `python3 -B "$PWD/tmp/j/race.py"` rc 0, оба delete дают `REESTR_ZAKRYTIJ_NEDOSTUPEN`. Гонка ПОСЛЕ решения допуска исключена контрактом; этот замер относится к чтению, не испытывает исключённый runtime-интервал.
ОСТАТОК: К-16 — н/п в узком вызове: компрометация установки исключена; её ловцы оператор/CI, не утверждается проверка за пределами санкции. Живую доставку четырёх сессий также не проверял.

## Обманные мутации и положительный контроль

`python3 -B "$PWD/tmp/j/mutations.py"` — rc 0; изменения в одноразовом клоне `$PWD/tmp/j/mutant` с собственным `.git`. Каждая замена в `scripts/lib_closed_subject.sh` предъявлялась отдельно существующей батарее `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo . --cell <cell>`; результаты — rc батареи:

| Мутация | race-link-delete | race-link-closed-control | race-link-open-control |
|---|---:|---:|---:|
| Удаление новой проверки | 1 | 0 | 0 |
| `!= "$f"` → `== "$f"` | 0 | 1 | 1 |
| Убрать `! -r "$put"` | 0 | 0 | 0 |
| Перенести проверку внутрь последующей ветки `-e/-L` | 1 | 0 | 0 |
| `return 2` → `return 1` | 1 | 0 | 0 |

Сырой показательный вывод удаления, переноса и return 1: `ADMISSION race-link-delete rc=0 stdout='' stderr=''`, `CELL race-link-delete KRASNO ... got=(0, '', '')`, `CELLS=1 KRASNYE=1`. Инверсия в closed-control: `ADMISSION ... rc=1 ... REESTR_ZAKRYTIJ_NEDOSTUPEN`, а ожидался `PREDMET_ZAKRYT`; в open-control аналогичный отказ вместо rc 0. Для снятия `-r` зелёны только три названные адресные клетки; полного прогона этой мутации нет. На данный момент не показано, что эта мутация нарушает свойство: выше дополнительно проверяется `-r "$f"`, совпадение разрешённых путей проверяется отдельно. Зелёную дефектную реализацию на полном прогоне не предъявляю.

`W=bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`:
- `W --repo .` rc 0, `CELLS=374 KRASNYE=0`, включая честные открытый и закрытый link-controls и `race-link-delete`.
- `W --stabs` rc 0; механизм сначала полностью исполняет честную модель, затем все связи каталога. Выдача фонового инструмента оборвалась на `CELL unknown-sudit-critic-escape-no-row rc=0`, итоговая строка не доставлена; о дефекте инструмента сообщено в `xd://report_issue`. Поэтому не представляю финальный счётчик как наблюдавшийся вывод. Каталог отдельно: `W --catalog` rc 0, `CELLS=374 MUTANTS=74 LINKS=74`.
- Адресно `W --stabs --cell race-link-delete` rc 0: `LINK carrier-check-removed race-link-delete rc=1`, `MUTANTS=1 LINKS=1 ZHIVYH=0`; `W --stabs --cell race-directory` rc 0: `LINK second-read-error-is-open race-directory rc=1`, `MUTANTS=1 LINKS=1 ZHIVYH=0`.
- `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck W --sintaksis` (фактически переменная перед полным вызовом bash) rc 0.
- `bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --repo .` rc 0: `КЛЕТКИ 16 КРАСНЫХ 0`.

Отдельный `--model` не запускался: положительный модельный контроль входит в начало полного `--stabs`. `check_sdacha --run`, полный check_zones и живой `--sudit` намеренно не запускались по заданию. Мутации отказа 127, константы и постороннего PATH за границей узкой дельты отдельно не воспроизводились; прежний арбитраж содержит их оценку.

## Карта классов

К-01: чисто — setup rc 0, catalog и sintaksis rc 0.
К-02: чисто — прямые delete/directory/rewrite/retarget на двух путях соответствуют решению Arb235a.
К-03: чисто — приведённый git diff --exit-code по неизменным дверям и контракту rc 0; другие изменения 239 указаны выше.
К-04: чисто — зона implementer содержит lib_closed_subject.sh, зона architect — семейство 235.
К-05: ссылка — команды и rc в разделе контроля; иные критерии вне узкого вызова.
К-06: ссылка — прежний арбитраж исследовал отказ инструментов; нового повтора PATH нет.
К-07: чисто — W --repo . rc 0; --stabs rc 0 с честной моделью; link-controls и прямая дверь испытаны.
К-08: чисто — race-link-delete и обе непосредственные гонки удаления отказали; мутация удаления проверки поймана.
К-09: чисто — основной и резервный путь, удаление, каталог, переписывание и перенаправление проверены напрямую.
К-10: чисто — для обоих путей зафиксированы rc, stdout и полный stderr.
К-11: чисто — внешние Git-миры и родитель процесса не изменяют production двери.
К-12: чисто — sintaksis rc 0 с указанным shellcheck.
К-13: н/п — секреты не относятся к изменению.
К-14: чисто — open-control на обоих путях rc 0 и пустой вывод, closed-control отказ с причиной.
К-15: чисто — адресные стабы двух race-клеток пойманы; полный --stabs rc 0, ограничение вывода указано выше.
К-16: ссылка — доверенная установка и гонка после допуска остаются за прежней границей контракта, ловцы оператор/CI и live-суд.
К-17: н/п — продуктовая архитектура 188 и sourceCanon не объявлены для предмета.
