accept
OBJECT=dcb62ebcbf6815f7720ebf0878f60761a5a04f2b

СУД: repo=dev-harness; предмет=246; фаза=контракт; роль=critic; вызов=2/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit246b; модель-факт=openai-codex/gpt-6.1-terra; SHA=dcb62ebcbf6815f7720ebf0878f60761a5a04f2b; предыдущий=verdicts/critic/contracts-246-v1-vyzov1-fail.md; исключение=повтор ремонта доказанного блока R-0833

# Повторный суд контракта 246

Область — закрытие К-03/К-08 предыдущего FAIL и последствия коммита dcb62ebcb относительно 26a59b597, не новый полный поиск. Прежний вердикт сохранён рядом. Набор артефактов полон. Г-4 теперь расширяется, а не заменяется: `build.py` читает G4_OLD из закреплённого BASE и строит G4_NEW как старый текст плюс предложение 246; контракт И2/И4 требует его в обоих носителях. Клетки `norm-g4-config`, `norm-g4-role` сравнивают каждый носитель с этим текстом, а соответствующие стабы удаляют прежнюю норму. Тем самым предыдущий класс закрыт шире одного носителя.

Советы первого вызова адресованы новыми клетками `proof-stale-addressed` и `freeze-invalid-receipt` и соответствующими стабами; новый именованный отказ receipt объявлен в И3, дословная R-0833 добавлена в AGENTS_PROPOSAL.md. Сам AGENTS.md дельтой не меняется; фиксация слова в docs/owner и Н-запись остаются за orchestrator.

СОВЕТ fixtures/workshop_project/bjudzhet_krugov_246/build.py:114 — три собственные мутации предыдущего критика (`freeze-text-bypass`, `duplicate-bypass`, `zamok-pattern-removed`) не перенесены в MUTATIONS как отдельные адресные стабы, хотя предыдущий вердикт записал их результаты. ОСТАТОК тестовой батареи, не установлен дефект честного production; очередь architect, ловец reviewer после добавления трёх адресных стабов. Предыдущая `stale-bypass` перенесена.

## Карта классов

К-01: чисто — `check_sdacha.sh --run` rc0, карта 17/17 и дельта 2.
К-02: чисто — вход: дословное R-0833 в AGENTS_PROPOSAL.md и задании.
К-03: чисто — вход: закреплённый BASE Г-4, G4_NEW=G4_OLD плюс предложение; И2/И4 и соседняя мутация ниже.
К-04: чисто — вход: зоны не менялись, precision-gate rc0.
К-05: чисто — вход: новые клетки и стабы указаны в сдаточном листе.
К-06: чисто — вход: без изменений с вызова 1.
К-07: чисто — вход: без изменений с вызова 1.
К-08: чисто — вход: обе клетки сравнивают полный Г-4, соседние мутации красны; отсутствие трёх старых стабов — совет выше.
К-09: чисто — вход: новая клетка stale-addressed помещает новый вердикт внутрь разрешённых путей.
К-10: чисто — вход: freeze-invalid-receipt проверяет rc, именованный stderr и неизменность frozen refs.
К-11: чисто — вход: G4_OLD получен из закреплённого BASE, не носителя под проверкой.
К-12: чисто — вход: без изменений с вызова 1.
К-13: н/п — секретов нет; без изменений с вызова 1.
К-14: чисто — вход: стабы задают честных соседей в MUTATIONS, у собственной мутации честная модель зелёная.
К-15: чисто — вход: SDACHA объявляет 35 production-red и 23 стаба; лист rc0.
К-16: чисто — вход: без изменений с вызова 1.
К-17: н/п — архитектура 188 не применима; без изменений с вызова 1.

## Проверено

- `git remote -v`; `git remote add origin …`; `git fetch origin wip/246/critic`; `git switch -C wip/246/critic dcb62ebcbf6815f7720ebf0878f60761a5a04f2b`; `git rev-parse origin/wip/246/critic` — rc0, origin совпал с OBJECT.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object dcb62ebcbf6815f7720ebf0878f60761a5a04f2b --subject 246 --role critic` — rc0.
- `git diff 26a59b597 dcb62ebcb` по контракту, батарее и листу; `git show 710b7c73e:verdicts/critic/contracts-246-v1.md` — rc0.
- `git show 91c3fd1f10c9dabe7110a1b34535e04cf2b9c769:config/judges-policy.json | jq -r '.norms["roles/orchestrator.md"]["Г-4"]'` — rc0, источник прежних предложений.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md` — rc0, OK.
- В чистой среде `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md --run` — rc0, `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=2)`; внутри листа последовательно выполнялись модель, стабы, production-before и прочие двери.
- Собственная соседняя атака `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B "$PWD/tmp/j/attack246.py"` — rc0. Одноразовая installation BASE с честной моделью; после зелёной соответствующей клетки в каждом носителе удалено только прежнее положение «При ARBITRATION_REQUIRED созови arbiter автоматически с открытыми блоками и позицией автора; », не весь Г-4. Сырой вывод:

```text
config RED G4_MIGRATION_CONFIG HONEST_BEFORE_GREEN
role RED G4_MIGRATION_ROLE HONEST_BEFORE_GREEN
```

- `bash scripts/pre_judge.sh verdict ...` — первоначально rc1 KARTA_NE_SHTATNA: пояснение после ссылки карты не отвечало грамматике; карта переформулирована прямыми статусами, повтор rc0 VERDICT_BRANCH=wip/246/critic.

## Непроверенное

`pre_critic.sh` — официальная дверь оркестратора по заданию, не повторялась. Реализация production, слитый CI и owner-коммит устава ещё отсутствуют и здесь не судились. Полный поиск по неизменённым поверхностям не повторялся.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit246b` — rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit246b	dcb62ebcbf6815f7720ebf0878f60761a5a04f2b
critic	openai-codex/gpt-6.1-terra	allowed	Crit246b	dcb62ebcbf6815f7720ebf0878f60761a5a04f2b
```
