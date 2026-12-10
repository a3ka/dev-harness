accept
OBJECT=49ccdbd96855d861979fdbeb7328bb22d8ba2f7c
СУД: repo=dev-harness; предмет=229; фаза=реализация; роль=adversary; вызов=1/2; сессия=Adv229c; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=49ccdbd96855d861979fdbeb7328bb22d8ba2f7c; предыдущий=нет; исключение=R-0780/V-0339

## Вывод

В проверенном узком срезе нарушение production не обнаружено. Прежняя слепота к удалению GIT_GRAFT_FILE закрыта двумя различающими клетками; они наблюдают именно ложный START, а не произвольное падение. Честный сосед зелёный. При testFinding=residual замечание только к тесту не является production FAIL. Сверка записи суда и независимости — за оркестратором согласно заданию.

## Собственное исполнение

`git fetch origin main wip/229/adversary wip/int-229/e/orchestrator` rc 0; `git rev-parse origin/wip/int-229/e/orchestrator` = OBJECT. `git switch -C wip/229/adversary OBJECT` rc 0. `bash scripts/pre_judge.sh setup --repo "$PWD" --object OBJECT --subject 229 --role adversary` rc 0, JUDGE_SCRATCH=<копия>/tmp/j.

Далее W = `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh`. Все прогоны последовательные, настоящий Git и дверь, приватный мир; `--repo .` относится к неизменному OBJECT.

- `W --repo . --case grant-git-grafts` и `grant-git-grafts-env`: обе rc 0, `isolated ancestry rc 1; attacked ancestry rc 0; origin/main unchanged`, дверь rc 1 ARBITRATION_REQUIRED, `new_rows []`, `KLETKI 1 KRASNYH 0`.
- `W --repo . --case grant-interruption`: rc 0, `one START; second refused; history unchanged`. Положительный контроль.
- `W --repo . --case` для `grant-second-use`, `grant-replayed-row`, `grant-future-refs`, `grant-git-replace`, `grant-two-lines`, `grant-crlf-line`, `grant-duplicate-key`, `grant-owner-suffix`: каждый rc 0, `KLETKI 1 KRASNYH 0`. Для пяти последних клеток дверь rc 1 ARBITRATION_REQUIRED, `new_rows []`; future-refs сообщает идентичность rc/output/START до и после.

## Мутации — отдельно от production

Одноразовый клон `git clone --no-hardlinks --no-checkout . "$PWD/tmp/mutant"` и checkout OBJECT; каждую мутацию устанавливали отдельно копированием соответствующего файла `fixtures/workshop_project/judges_policy_229/stabs/<стаб>/scripts/judges_policy.py` в `tmp/mutant/scripts/judges_policy.py`. Команда `W --repo "$PWD/tmp/mutant" --case <клетка>`:

| Стаб / удалённая защита | Клетка | rc | Наблюдение |
|---|---|---:|---|
| grafts-env-enabled / принудительный GIT_GRAFT_FILE=/dev/null | grant-git-grafts | 1 | attacked ancestry 0, `PUSCHEM`, новый START, `KRASNO RC 0!=1` |
| тот же | grant-git-grafts-env | 1 | attacked ancestry 0, `PUSCHEM`, новый START, `KRASNO RC 0!=1` |
| тот же, честный сосед | grant-interruption | 0 | `one START; second refused; history unchanged` |
| grant-read-replaced-objects / --no-replace-objects | grant-git-replace | 1 | `PUSCHEM`, START, `KRASNO RC 0!=1` |
| grant-normalize-crlf / нормализация CRLF | grant-crlf-line | 1 | `PUSCHEM`, START, `KRASNO RC 0!=1` |
| grant-first-of-many / принятие одной из нескольких строк | grant-two-lines | 1 | `PUSCHEM`, START, `KRASNO RC 0!=1` |
| grant-collapse-duplicate-key / object_pairs_hook | grant-duplicate-key | 1 | `PUSCHEM`, START, `KRASNO RC 0!=1` |

ОСТАТОК: К-08 — не укусил: `W --repo "$PWD/tmp/mutant" --case grant-git-grafts` и `grant-git-grafts-env`, rc 1, обе различают удаление защиты; честный grant-interruption rc 0. Ранее Adv229b на другом OBJECT показал пропуск этой мутации; его заблокированный средой вердикт — историческое свидетельство, не результат данной сессии.

Граница НЕ ЗАЩИЩАЕТ: компрометация самой доверенной проекции origin/main и ложь издателя о слове владельца; ловец reviewer/владелец. Предыдущее наблюдение Adv229b о cross-role RELEASE следует содержательно оценить reviewer: строка о данном OBJECT и адресность роли допускают разные прочтения; данный суд этот случай не воспроизводил.

## Непроверенное

Полный W, --stabs, catalog, syntax, соседние батареи и rollout не запускались; результаты автора не подменяют собственных наблюдений. Индивидуально не воспроизведены остальные векторы из задания (alternates, shallow, packed/symbolic refs, переменные и настройки Git кроме двух graft-миров), сырые вариации сообщений кроме названных клеток, NUL/non-UTF8, длинное сообщение, nested duplicates и `splitlines()` как отдельная мутация. Они описаны в предшествующем вердикте Adv229b на f6d2b107, но не заявляются исполненными здесь. Классы отказа с кодами 127/1, пустой вход и неправильное поле отдельно не атакованы в этой сессии. Проверка 169 клеток и связей целиком остаётся приёмке оркестратора/reviewer.

## Карта классов

К-01: чисто — setup rc 0, форма и адрес выше.
К-02: н/п — sourceCanon не объявлен, слово R-0780/V-0339 дано заданием.
К-03: н/п — соседние frozen-батареи самостоятельно не запускались.
К-04: чисто — verdict в зоне adversary; checkout OBJECT.
К-05: н/п — полная сдача вне узкого прогона.
К-06: н/п — искусственный отказ среды не предъявлялся.
К-07: чисто — grant-interruption rc 0 на OBJECT и мутанте.
К-08: чисто в проверенном срезе — шесть отдельных предъявлений красные, таблица выше.
К-09: н/п — варианты входа за пределами названных клеток не воспроизводились.
К-10: чисто в проверенном срезе — дверь и START наблюдаются в graft-мутанте, на OBJECT START отсутствует.
К-11: чисто в проверенном срезе — настоящая проверка git ancestry до двери в graft-клетках.
К-12: чисто в проверенном срезе — CRLF, две строки, duplicate-key отвергнуты клетками.
К-13: н/п — секреты предметом этого среза не являются.
К-14: чисто в проверенном срезе — положительный grant-interruption rc 0.
К-15: н/п — полный каталог не исполнялся.
К-16: чисто в проверенном срезе — две подмены graft при неизменном origin/main отказаны; компрометация проекции названа границей.
К-17: н/п — станционные двери без продуктовой архитектуры.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv229c` rc 0, полный вывод перед коммитом:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv229c	49ccdbd96855d861979fdbeb7328bb22d8ba2f7c
adversary	openai-codex/gpt-6.1-terra	allowed	Adv229c	49ccdbd96855d861979fdbeb7328bb22d8ba2f7c
```
