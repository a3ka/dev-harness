accept
OBJECT=2b13066291e7f77cb7940d0f9e5966d249690555
СУД: repo=dev-harness; предмет=258; фаза=реализация v1; роль=adversary; вызов=2; сессия=Adversary258b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=2b13066291e7f77cb7940d0f9e5966d249690555; предыдущий=verdicts/adversary/contracts-258-impl-v1-vyzov1.md

Узкий повтор по норме 246. Фактическая модель: `bash scripts/models_actual.sh --tsv --bind --session Adversary258b`, rc0, две записи `adversary openai-codex/gpt-6.1-terra allowed`. Авторы дельты — implementer `8d6852345` и architect `2b1306629`, не судья. `git diff --stat 135798746ca5461dbdf4c52fe668be2bcbf6b39b OBJECT`: единственный production-файл `scripts/lib_fast_track.py`; остальные — `fixtures/workshop_project/fast_track_258/`.

| Проверено | Как | Результат |
|---|---|---|
| (а) прежний блок | `probe.evaluate('done-fence-mixed', ROOT, '')` — исходный вход ```/~~~/класс/``` в committed карточке | True, subject rc1, stdout пустой, отказ полного пути; probe проверяет отсутствие done-тега и неизменность refs. Исходный вызов из предыдущего вердикта с `None` теперь даёт AttributeError из-за изменённого интерфейса; с пустой строкой мутации rc1 и `TAG_EFFECT` как ожидается при отрицательном входе в позитивной клетке. |
| (а) committed classify | Комбинации в отдельном Git-репозитории, каждый `card.md` закоммичен; `python3 -B scripts/lib_fast_track.py classify --repo R --card card.md` | rc0 not-fast: закрытие из 3 после 4 backtick; ` ``` x`; разные символы; открытие с 3 пробелами; незакрытый до `## `; вложенные разные символы и пустая строка; CRLF; проза; класс после `## `. rc0 fast: 4 ведущих пробела не открывают fence, цитированный fence не открывает его, информационная строка с правильным закрытием, более длинное закрытие, табы после закрывающего. Дубликат и конфликт rc1 `FAST_TRACK_CLASS`. |
| (б) И1/И4 и rc-карта | production батарея и committed classify выше | `--repo .` rc0 `CELLS 188 FAILURES 0`; среди них 15 и 30 строк зелёные; меньше/больше и дубли отказаны, CRLF и честные соседи зелёные. Граница до первого `## ` сохранена. |
| (в) фикстуры и модель | `git diff 135798746ca5461dbdf4c52fe668be2bcbf6b39b OBJECT -- fixtures/`; чтение model.py | Основная логика прежних клеток не ослаблена, scope-output усилен замкнутым алфавитом. Модель отслеживает исходную строку открытия и проверяет знак и длину; дефектный boolean убран. |
| (г) собственные мутанты | Временная копия scripts, `probe.evaluate(cell, copy, '')` и честный сосед | boolean, длина, символ, закрытие с текстом и незакрытый fence пойманы адресной клеткой при зелёном соседе. Снятие ограничения 3 ведущих пробелов не поймано: ОСТАТОК ниже. |

## Собственные мутации и остаток проверки

Каждая мутация производилась заменой в приватной копии `scripts/lib_fast_track.py`; субъект — `probe.evaluate` с копией, клетка и сосед ниже. `False` — клетка красная, `True` — зелёная. Гарантия избирательности: у каждого из первых пяти мутантов `RC,TAG_BEFORE_DENIAL,REFS_CHANGED`, subject rc0 `v1`, сосед True rc0.

| Мутация | Красная клетка | Зелёный сосед |
|---|---|---|
| Старый `fenced = not fenced` | done-fence-mixed | done-fence-closed |
| `fence_closes`: убрать `len(marker) >= length` | done-fence-short-close | done-fence-longer-close |
| `fence_closes`: убрать `marker[0] == char` | done-fence-mixed | done-fence-closed |
| убрать `[ \\t]*$` из FENCE_CLOSE | done-fence-text-close | done-fence-closed |
| не открывать fence при отсутствии последующего закрытия | done-fence-single-unclosed | done-fence-closed |
| заменить `{0,3}` на `*` в FENCE_OPEN/FENCE_CLOSE | done-fence-indented-close True | done-fence-closed True |

Предыдущий stderr-мутант: `probe.evaluate('scope-absolute-ref', ROOT, 'scope-stderr')` → False `SCOPE_OUTPUT`, subject rc2, stderr `fatal: Needed a single revision\nNOT_DETERMINED: refs.base\n`; `scope-safe` с тем же мутантом → True rc0. Закрыто.

ОСТАТОК architect, не FAIL при честном production: мутация `FENCE_OPEN/FENCE_CLOSE: {0,3} → *` прошла все 24 `done-fence-*` и `make-fence-*` клетки (`probe.evaluate(case, copy, '')` → True для каждой). Достижимый committed вход `# test\n```\n    ```\nКЛАСС РИСКА: быстрый\n```\n## End\n`: честный `python3 -B scripts/lib_fast_track.py classify --repo R --card card.md` rc0 `not-fast`; мутант — rc0 `fast`. Следствие — проверка не отличает разрешённую длину отступа закрытия. Это недостаточность теста, не наблюдённый production-дефект; `judges.policy.testFinding=residual`.

## Границы

НЕ ЗАЩИЩАЕТ с ловцом adversary в контракте нет. Остатки вызова 1 (merge-коммит, NUL/BOM, TOCTOU HEAD) не повторялись в данном scoped-вызове. NOT_RUN: живой GitHub API, продуктовые репозитории и релиз harness-stable.

## Сдаточные прогоны

Каждый тяжёлый запуск: новый системный TMPDIR, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=3500. Запуски батареи последовательны.

- `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model`: rc0 `CELLS 188 FAILURES 0`.
- Та же команда с `--stabs`: rc0 `ZHIVYH 0`, все 48, в том числе 13 новых, `NAMED_RED True HONEST_NEIGHBOR True CONTROL True`.
- С `--catalog`: rc0 `CELLS 188 STABS 48`; с `--sintaksis`: rc0; с `--compat --repo .`: rc0 `COMPAT_FILES 125`.
- `python3 -B fixtures/workshop_project/fast_track_258/context.py`: rc0 `FROZEN 444 INTERSECTIONS 464 CELLS 188 STABS 48`.
- `python3 -B fixtures/workshop_project/fast_track_258/before_fences.py`: rc0, исторический subject rc1 `CELLS 188 FAILURES 12`, `BEFORE_RED 12 BEFORE_GREEN 176`; точный набор — обе двери done/make и шесть суффиксов mixed, short-close, text-close, tilde-mixed, mixed-crlf, unclosed-mixed. На OBJECT все 12 зелёные в `--repo`.
- `python3 -B fixtures/workshop_project/fast_track_258/verify.py --after`: rc0 `AST_CELLS 188 RUN_GREEN 188 AST_STABS 48 RUN_CAUGHT 48`, `AUTHOR_FAILURES []`; evidence.json, evidence.txt и SDACHA.md восстановлены через `git checkout --` после прогона.
- `bash scripts/check_provodka.sh . contracts/258-fast-track.md`: rc0; `bash scripts/check_ceilings.sh .`: rc0.
