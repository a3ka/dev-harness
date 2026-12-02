FAIL
OBJECT=d96471fd692c1993b4cf186897597f3bd961ca0d

СУД: repo=dev-harness; предмет=177; фаза=impl-v1; роль=adversary; вызов=3 (полный, после двух обрывов провайдера без вердикта; слово владельца R-0458); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary177c; предыдущий=critic accept. Авторы дельты: implementer, architect, orchestrator; судья независим от авторов. Кандидат — неизменяемый OBJECT; испытания выполнены в отдельном клоне и мирах внутри собственной копии. Кодовый, рисковый предмет; суд adversary перед reviewer. По config/judges-policy.json testFinding=residual: замечания только к тестам ниже направляются architect; блоки основаны на наблюдаемом production-коде.

## БЛОКИРУЕТ — путь подключения выбирает неверный дом библиотеки

ОБЯЗАТЕЛЬСТВО: инварианты 1–3, дом определяется самой исполняемой библиотекой, а объединяются только реестры проекта и этой установки. СОСТОЯНИЕ: исполняемая `install/scripts/lib_owner.sh`; её символьная ссылка `linked/scripts/lib_owner.sh`; разные реестры install и linked; обычный проект с неизменными SHA и профилями. НАБЛЮДЕНИЕ: при одинаковой библиотеке и проекте реестр linked даёт разрешения при пустом реестре install: настоящий check_zones возвращает 0 вместо 1 с семью отказами. Причина: `__OWNER_LIBRARY_SOURCE` сохраняет имя ссылки и `dirname` вычисляет дом по ней, не по самой библиотеке. Это не подмена Git или памяти и не вопрос доверия содержанию санкции: выбран другой файл, чем требуется инвариантом. Требуемое свойство: источник определяется физическим местом исполняемой библиотеки независимо от пути подключения.

Воспроизведение из чистого OBJECT в своей копии (создать пустой scratch внутри копии; используются настоящие построители мира и CLI):

```bash
mkdir -p .ctr-177
python3 - <<'PY'
from pathlib import Path
import sys, shutil
r=Path.cwd(); b=r/'.ctr-177'
sys.path.insert(0,str(r/'fixtures/workshop_project/zony_proektnyj_reestr_177'))
import probe
p=b/'project'; shas,paths=probe.world(p)
a=probe.materialize(b/'install',r)
l=b/'linked'; shutil.copytree(a,l)
(l/'scripts/lib_owner.sh').unlink()
(l/'scripts/lib_owner.sh').symlink_to(a/'scripts/lib_owner.sh')
probe.put(l/'registry/owner-overrides.tsv',b''.join(probe.row(s,p) for s,p in zip(shas,paths)))
for name,subject in [('linked',l),('actual',a)]:
 rc,out,err=probe.cli(subject,p)
 print(name,'rc=',rc)
 print('\n'.join(x for x in err.decode().splitlines() if 'FAIL ' in x))
PY
```

Измерено: `linked rc= 0`; `actual rc= 1`, семь строк `FAIL коммит вне зоны`. API-подтверждение на одном SHA: чужой источник через ссылку `rc=0`, физическая библиотека при пустом собственном источнике `rc=1`. Штатная W на OBJECT дала `KLETKI=35 KRASNYE=0`: она не моделирует подключение той же библиотеки через ссылку. Это ложный зелёный на достижимом состоянии, а не только замечание к тесту.

Ещё одно проявление того же класса причины: инвариант 1 прямо исключает cwd из определения дома, но при `cd install; source scripts/lib_owner.sh; cd project; ROOT=project; owner_override_project_init` относительное имя разрешается уже из другого cwd. При действительной строке в установке измерено `station=EMPTY`, `owner_override_has` rc 1; после `source "$absolute_install/scripts/lib_owner.sh"` и init та же строка дала rc 0. Для воспроизведения в мире выше сначала скопировать `linked/registry/owner-overrides.tsv` в `install/registry/owner-overrides.tsv`, затем из install подключить библиотеку относительным путём, перейти в project и вызвать init и lookup с одной из семи пар. Исправление должно учитывать и относительное подключение, и ссылку.

## Контекст ROOT

В одном процессе после успешного init и запроса к Alpha смена ROOT на второй клон с текущим repoId Beta без повторного init дала `owner_override_has` rc 0; повторный init дал rc 1. Аналогично при одинаковом текущем repoId, но недоступном SHA в Git второго корня: `first_rc=0`, `other_git_no_reinit_rc=0`, `other_git_reinit_rc=1`. Индекс перечитан, но идентификатор проекта и кеш соответствия остались от предыдущего корня. Инвариант 5 требует привязку кешей к обоим корням; вместе с тем API требует init после задания ROOT, поэтому здесь отдельно отмечена неоднозначность обязанности повторной инициализации при смене ROOT, без самостоятельного блока. Батарея при смене ROOT повторно вызывает init.

## Позитивный контроль и собственные мутанты

W = `bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh`. На OBJECT `W --repo .` rc 0, `KLETKI=35 KRASNYE=0`. Каждая приведённая ниже замена делалась отдельно в `scripts/lib_owner.sh` одноразового клона; после неё запускался полный `W --repo .`, затем исходные байты восстанавливались. Пять замен не входят в каталог 18 штатных стабов:

| Замена | Результат полного W |
|---|---|
| В перечне станционных ключей `process|mint` оставить только `process` | rc 1, ровно `api-mint RESULT_RC`, KRASNYE=1 |
| Вместо `process|mint` разрешить `process|skip-version` | rc 1, ровно `api-mint RESULT_RC`, KRASNYE=1 |
| Перед существующей проверкой даты вставить `if [ "${__OWNER_UNTILS[$i]}" != "never" ]; then continue; fi` | rc 0, KRASNYE=0 |
| Перед проверкой области вставить `if [ "$scope" = "*" ]; then continue; fi` | rc 0, KRASNYE=0 |
| В ветви сопоставления области `"${scope%/\*}"/*) ;;` заменить на `"${scope%/\*}"/*) continue ;;` | rc 0, KRASNYE=0 |

ОСТАТОК, ловец architect: три зелёных мутанта не являются дефектом честного OBJECT, но показывают непривязанность W к допустимым состояниям ограниченного срока, `*` и `dir/*`. На настоящем Git-мире и одной станционной строке отдельный API-контроль дал для каждой пары оригинал/мутант соответственно rc `0/1`: срок `2099-12-31`, область `*` с запросом `file`, область `dir/*` с запросом `dir/file`. Позитивные ответы оригинала подтверждены отдельным контролем полей; остальные штатные батареи 228 также проходили без замены клеток. После исправления блока проверять адресно подключение по ссылке и относительному пути, а также зависимый регресс; не подменять контракт ограничением на абсолютный путь.

## Граничные и остаточные случаи

- Реальные исторические коммиты с repoId Alpha: совпадение rc 0; другая строка, другой регистр, число, массив, null, пустая строка, объект, отсутствие поля, отличие завершающим переводом строки — rc 1 при текущем Alpha. Короткий SHA дал rc 2 с `OWNER_OVERRIDES_INVALID`; другая полная строка SHA, путь и actor, а также истёкший срок — rc 1. Точные значения и `dir/*`, `*`, срок `2099-12-31` — rc 0.
- В источнике установки ключи process и mint дали rc 0; skip-version, charter и protected — rc 1. Совпадающая строка не скрыла битый второй источник: битый локальный и битый станционный — rc 2 с диагностикой. Дубликат, каталог и недействительная ссылка источника — rc 2; оба источника пусты — rc 1.
- Проверка отказа инструмента отдельно от доверенной среды: при штатном Git lookup rc 0; временная Bash-функция Git с rc 127 дала lookup rc 1; такая функция jq дала init rc 2 с `OWNER_OVERRIDES_INVALID`. Это моделирование отказа, не проверка отсутствия программ в PATH; PATH штатных скриптов не менялся.
- Ненумерованная строка `НЕ ЗАЩИЩАЕТ` с ловцом adversary: другой клон с тем же repoId и тем же доступным SHA получил разрешение, rc 0; это объявленная граница доверия repoId, не нарушение. Другие ненумерованные строки остатка оставляют содержание решения владельцу, исторические SHA без профиля и прочие двери — отдельному предмету, живой паритет — reviewer. К-NN с ловцом adversary в контракте 177 не перечислены.

## Команды приёмки и CI

- W на BASE `a53c8c9602327be636bc099239fc8eb6a725754c`: rc 1, `KLETKI=35 KRASNYE=15`, есть именованные RESULT_RC и RESULT_DIAG. На OBJECT: rc 0, `KLETKI=35 KRASNYE=0`. `--model`: rc 0; `--stabs`: rc 0, `STABS=18 ZHIVYH=0`; `--catalog`: rc 0, `KLETKI=35 STABS=18 BINDINGS=18`; `--sintaksis` с указанным pinned shellcheck: rc 0, `SYNTAX rc=0`.
- historical-seven пересчитал Git object hash каждого из 7 commit, 7 tree и 1 blob перед использованием; все семь исходных SHA и запросов успешны. Это не представляется полным историческим клоном.
- Неизменные `red_owner_overrides_228.sh --repo .`, `red_check_zones_incr_207.sh --repo .`, `red_incr_pustoe_okno_217.sh --repo .`, `red_okno_frozen_v_pr_218.sh --repo .`: все rc 0, соответственно 196, 50, 41 и 254 зелёные клетки.
- `check_spec_ready.sh`, `check_provodka.sh --grammar`, `check_provodka.sh` без флага, `check_consumers.sh`, `check_precision_gate.sh`, `pre_critic.sh` с SDACHA_OKRUG=1, `gen_ci_steps.sh --check` и `reference.py --context` — rc 0. `check_sdacha.sh ... --run` без настройки pinned shellcheck: rc 1, строка 17 сообщила фактический rc 2 у `--sintaksis`; повтор с `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`: rc 0, `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)`, 739 с. Это зависимость среды, не отдельный блок продукта.
- PR 1577 head=OBJECT. GitHub API для run 46885471145: attempt 1 conclusion=failure, attempt 2 conclusion=success; формулировка задания об успехе attempt 1 не подтвердилась. `bash scripts/ci_klass.sh dokaz d96471fd692c1993b4cf186897597f3bd961ca0d` rc 0. Живая приёмка Complior-agent остаётся обязанностью orchestrator до тега ядра 12; синтетический контроль её не заменяет.
