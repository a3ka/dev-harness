accept
OBJECT=c5a4116326ec7103fc900d1b84e95bb873998c08
СУД: repo=dev-harness; предмет=255; фаза=реализация v1; роль=adversary; вызов=1; сессия=Adversary255a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=c5a4116326ec7103fc900d1b84e95bb873998c08; предыдущий=нет.

## Обязательства

| Пункт | Проверка | Результат и граница |
|---|---|---|
| И1 | B --repo ., собственные входы и сосед с номером 4 | Адресные входы обеих ролей и explicit/legacy зелёные; иные blob/call/carrier/role и пустой реестр — конфликт без тега. Собственная проверка четвёртого номера зелёная. Слабость постоянной батареи к константе — ниже, не дефект чистого OBJECT. |
| И2 | B --repo ., B247 --repo ., собственные bool/число/пустой/омоглиф/плохой owner | Реестр целиком отвергается при испорченных полях; лишнее поле, дубли ключа и blob, неверный kind/отсутствие owner — отказ. |
| И3 | worktree-record, subject-record, no-origin, broken-registry, matching-broken-registry | При конфликте ошибки публикации — отказ; при совпадающем числе битый реестр не мешает. Проверены пустой и корректно переставленный реестр. |
| И4 | repeat-call, phase-conflict, long-denominator; B231/B224 | Дубликат и несовместимая фаза отказывают; прежняя нумерация, сортировка и отказы проверены смежными батареями. Отдельный FAIL-носитель не даёт тег. |
| И5 | python3 -B чтение реестра и контракта, karta_registry.py --file | Ровно четыре пары и адреса 263 совпадают с И5; reader rc0. Существование исходных blob и реальные теги 263 не проверялись. |

B = `bash fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh`. Все тяжёлые вызовы по одному, `TMPDIR=$(mktemp -d)` вне /home/harness, `PYTHONDONTWRITEBYTECODE=1`. На OBJECT `B --repo .` rc0 KLETKI 33 KRASNYH 0; `B --stabs` rc0 STABY 14 SVJAZI 17 ZHIVYH 0, полный контроль 33 зелён. `B --catalog` rc0 33/14/17; `B --sintaksis` rc0 SINTAKSIS 16 SHELLCHECK 2 SCHEMA_SELF_APPLICATION с shellcheck 0.11.0. `python3 -B fixtures/workshop_project/done_chislovaja_metka_255/context.py` rc0 FROZEN_SNAPSHOT 231 OVERLAPS 359 MISSING 0; `bash scripts/gen_ci_steps.sh --check` rc0. `bash scripts/check_sdacha.sh . contracts/255-done-chislovaja-metka-protivorechit-imeni.md --run` rc0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`; SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700 и тот же shellcheck. Заданный в письме путь `contracts/255-done-chislovaja-metka.md` не существует: эта дословная команда дала rc2 NOT_IMPLEMENTED; использован настоящий путь frozen-файла, его diff с frozen/contracts/255/1 пуст (rc0).

Команды B247/B231/B224 — `bash fixtures/workshop_project/{done_metki_247,done_round_compat_231,svezhest_verdikta_done_224}/red_<соответствующее-имя>.sh`:
- B247 --repo . rc0 KLETKI 28 KRASNYH 0; --stabs rc0 STABY 10 SVJAZI 13 ZHIVYH 0.
- B231 --repo . rc0 KLETKI 130 KRASNYH 0; --stabs rc0 STABY 33 SVJAZI 86 ZHIVYH 0, EXCEPTION247_ZHIVYH 0.
- B224 --repo . rc0 KLETKI 100 KRASNYH 0; --stabs rc0 STABY 23 SVJAZI 62 ZHIVYH 0, EXCEPTION247_ZHIVYH 0. Первый вызов --repo . был прерван без строки итога и rc после частичного зелёного вывода; завершённый повтор указан выше.
- Каталоги 231/224 rc0: 130/33/86 и 100/23/62.

`git diff origin/main OBJECT -- scripts/done_contract.sh scripts/karta_registry.py`: только новый адресный выбор и ограничение вида старой записи; вне четырёх production-путей implementer производственных изменений не обнаружено. Сравнение источников 247: клеток 24→28, носителей 11→12, связей 10→13; старых удалённых нет. В 224/231 дельта кода только pin и дополнения adapter, сами семейные клетки и стабы не удалялись. `git hash-object` канона 247, production-схемы и frozen 255/1 даёт один blob 706c58057501cb59964bc09b1db6cded8cf886b0.

## Собственные атаки

- На копиях в памяти, полный CLI в отдельных Git-мирах: временный `python3 -B adversary255_scratch.py`, rc0. Удаление валидации: missing-owner RED (субъект rc0 и лишний тег), hit-review GREEN. Игнор роли: wrong-role RED (rc0 и лишний тег), hit-review GREEN. Пустая таблица: no-record GREEN, hit-review RED rc1. Константа 3 против wrong-call и hit-review зелена в обоих случаях; полная батарея ниже показывает масштаб.
- Временный `python3 -B adversary255_inputs.py`, rc0. positive rc0 и annotated tag; role=true, call=3 числом, пустой carrier, Unicode-омоглиф, нулевой blob, иной subject в пути и невалидный owner_ref — каждый rc1 VERDICT_ROUND_CONFLICT без тега. FAIL-носитель rc1 `done: вердикт ревьюера FAIL`, без тега. Добавление посторонней корректной записи перед адресной даёт rc0. Другая формально корректная ссылка R-0000 тоже rc0: валидность полномочия опубликованного реестра явно вне модели угроз 255; не предъявляется нарушением И3/И5.
- `PATH=/nonexistent /bin/bash fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh --catalog`: rc127, `dirname: command not found`, `exec: python3: not found`, а не зелёная батарея. Это проверка неработающей среды, не утверждение о конкретном отказе production done. Она не исполняет заявленный в контракте код среды rc2; недоступность PATH исключена моделью угроз, а наличие утилит — предпосылка. Замечание только к оболочке теста.
- Изменение байта `fixtures/workshop_project/done_metki_247/model/karta-exceptions.schema.json` без обновления carrier hash: `B247 --catalog` rc2 `NOT_IMPLEMENTED: CARRIER_CHANGED model/karta-exceptions.schema.json`; байты немедленно восстановлены. В одноразовом локальном клоне изменено `additionalProperties` у элементов схемы 255 на true, закоммичен только scratch-канон, SCHEMA_PIN в builder 247 заменён на этот commit и builder выполнен rc0. `B247 --repo .` rc1 KLETKI 28 KRASNYH 1: numeric-extra-field-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL, сырой rc0. Это отдельная проверка изменённого пина, а не наблюдение дефекта оригинала.

## Остаток проверки: константа вместо результата

ОСТАТОК К-09, ловец architect; judges.policy.testFinding=residual. После точечной замены в копии `token="$_numeric_override${_numeric_den:+/$_numeric_den}"` на `token="3${_numeric_den:+/$_numeric_den}"` полный `python3 -B adversary255_constant.py` (та же suite и CASES 255, реальный мутированный carrier и production schema) дал rc0 KLETKI 33 KRASNYH 0. Все успешные новые исключения в этой батарее используют имя/call 3. При собственной валидной записи `contracts-777-impl-4.md`, call=4 и токене 1 в отдельном мире `python3 -B adversary255_neighbor.py` дал `HONEST fourth-call GREEN RAW_RC 0`, `CONSTANT_3 fourth-call RED RC,PIPES,ANNOTATED_TAG RAW_RC 1`, и VERDICT_ROUND_CONFLICT. Это измеренная слепота батареи к жёстко зашитому номеру, не доказанное нарушение честного production-кода; она не превращается в FAIL по политике residual.

Временные скрипты удалены. Для воспроизведения сохранить следующий текст как `repro.py` в корне одноразовой копии и выполнить `TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1 python3 -B repro.py`:

```python
import importlib.util, json
from pathlib import Path
root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('n255', root/'fixtures/workshop_project/done_chislovaja_metka_255/probe.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
p = m.prior; p.HERE = m.HERE; p.CASES = m.CASES; p.make_world = m.make_world
def install(home, carrier, repo, text, schema, origin=True):
    return m.original_install(home, carrier, repo, text, (repo/'registry/karta-exceptions.schema.json').read_text(), origin)
p.install247 = install
text = (root/'scripts/done_contract.sh').read_text()
old = 'token="$_numeric_override${_numeric_den:+/$_numeric_den}"'
new = 'token="3${_numeric_den:+/$_numeric_den}"'
assert text.count(old) == 1
mutant = text.replace(old, new).encode()
print('FULL_ERRORS', p.suite(mutant, m.CASES, 'CONSTANT_3', root))
def fourth(home, case):
    f = m.make_world(home, 'hit-review'); r = f['root']
    a = 'verdicts/review/contracts-777-impl-3.md'
    b = 'verdicts/review/contracts-777-impl-4.md'
    (r/a).rename(r/b); p.commit(r, 'fourth call')
    data = json.loads(f['registry']); data['exceptions'][0]['carrier'] = b
    data['exceptions'][0]['call'] = '4'; f['registry'] = json.dumps(data)
    f['head'] = p.g(r, 'rev-parse', 'HEAD'); return f
p.make_world = fourth
print('HONEST_ERRORS', p.suite(text.encode(), ['fourth-call'], 'HONEST', root))
print('MUTANT_ERRORS', p.suite(mutant, ['fourth-call'], 'CONSTANT_3', root))
```

ОСТАТОК: К-06 — не укусил; команда PATH-пробы выше дала rc127, а не успех. Граница «компрометация Git/PATH/установки», ловец adversary/reviewer; подмена самого исполняемого Git и установка реальных компонентов не испытывались.

## Карта классов
К-01: чисто — check_sdacha --run rc0, форма и nine doors.
К-02: чисто — frozen 255/1 и четыре пары И5 сверены с реестром.
К-03: чисто — B247/B231/B224 --repo и --stabs rc0.
К-04: чисто — git diff origin/main OBJECT и context.py rc0.
К-05: чисто — B --repo . наблюдает rc, обе трубы, тег и HEAD.
К-06: н/п — PATH исключён моделью угроз; rc127 вместо rc2 среды отражён выше.
К-07: чисто — honest hit-review и четвёртый вызов rc0 в независимых Git-мирах.
К-08: чисто — B --stabs rc0, 17 связей красны.
К-09: чисто — explicit/legacy обе роли, граница числа 4 испытана отдельно; остаток постоянной батареи описан выше.
К-10: чисто — oracle проверяет обе трубы, HEAD и annotated tag; свои отрицательные входы без тега.
К-11: чисто — blob снимается до вызова, schema и registry из опубликованного commit установки.
К-12: чисто — B --sintaksis rc0 и shellcheck 0.11.0.
К-13: н/п — секретов и реальных ПД в синтетических мирах нет.
К-14: чисто — matching-broken-registry, equivalent-json и числовой сосед дают ожидаемый rc0.
К-15: чисто — B --catalog rc0, 33 клетки, 14 стабов и 17 связей.
К-16: чисто — owner-other-valid rc0 относится к явно исключённой проверке полномочия публикации.
К-17: н/п — продуктовая архитектурная модель для станционной двери не объявлена.

## NOT_RUN и границы

Сеть, Complior-back, сверка четырёх blob с его историей и живой done на настоящих тегах не проводились; четырёх настоящих текстов носителей здесь нет. Не проводилось исчерпывающее независимое упражнение всех сочетаний полей, канон с заменённым pin проверен отдельной батареей 247, а не всеми 224/231/255. Положительные synthetic Git-миры не равны живому 263. Контракт не поручает двери проверять правдивость опубликованного R-номера: это owner/review и live done. Известные замечания shellcheck на чужих строках не предъявляются новым дефектом.
