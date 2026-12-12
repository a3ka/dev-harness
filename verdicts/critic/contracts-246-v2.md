accept
OBJECT=1219712eb1d6b8eaecaf1e472806e952402cc16a
СУД: repo=dev-harness; предмет=246; фаза=контракт v2; роль=critic; вызов=3 (узкий, v2; поправка среды вызова 2); сессия=Crit246v2d; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=1219712eb1d6b8eaecaf1e472806e952402cc16a; предыдущий=вызов 2 FAIL (среда)

## Область и решение

Узкая перепроверка потребителей и исправления записи байткода. Вызов 1 обнаружил pyc в scripts; вызов 2 получил красную вложенную пробу из-за TMPDIR внутри дерева. По заданию оркестратора TMPDIR теперь вынесен из дерева; `check_consumers.sh` с origin зелён. Исправление вызова 1 — запрет записи байткода, а не изменение предметной логики. Это не новый полный суд реализации. Предыдущее решение вызова 2 — отказ, связанный со средой, а не свидетельство дефекта продукта.

## Проверено лично

- `git fetch --no-tags origin main wip/246/critic wip/246/implementer`, переключение на OBJECT и `pre_judge.sh setup --repo "$PWD" --object 1219712eb1d6b8eaecaf1e472806e952402cc16a --subject 246 --role critic` — rc 0. Origin добавлен по инструкции: изначально отсутствовал.
- `git log --format='%h %an|%cn' fe77241e0..87e4cdabb`, `git show --stat --format=full 87e4cdabb`, `git show --stat --format=full b7b57501e`, `git diff fe77241e0 87e4cdabb`, `git diff 87e4cdabb b7b57501e`, `git diff b7b57501e f857f6dc0` — rc 0: первый коммит architect, только четыре строки потребителей/замера и пустая строка, одна точная строка разрешения владельца; второй implementer меняет только комментарий классификации; третий добавляет запрет записи pyc и `python3 -B`.
- `git diff --stat f857f6dc0 1219712eb -- contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md fixtures/workshop_project/bjudzhet_krugov_246/ scripts/judges_policy.py scripts/judges_repair.py scripts/zamok_predmeta.sh scripts/freeze_contract.sh config/judges-policy.json config/judges-repair.schema.json roles/critic.md roles/orchestrator.md roles/reviewer.md roles/adversary.md roles/arbiter.md roles/architect.md` — rc 0, вывод пуст.
- Последовательно в `env -i` с PATH и HOME текущей среды, `TMPDIR=/tmp/dev-harness-verify/crit246v2d/t`, `LANG=C.UTF-8`, `PYTHONDONTWRITEBYTECODE=1`, pinned `VALIDATE_STD_SHELLCHECK`, `SDACHA_TIMEOUT_SEK=1800`, `SDACHA_BUDZHET_SEK=2700`:
  - `bash scripts/check_consumers.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md` — rc 0, вывод пуст.
  - `bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh` — rc 0, все ветви all зелены.
  - `bash scripts/verify_antiplacebo.sh --scope drill_contract_change` — rc 0, 1 барьер, 1 фикстура, 1 предъявлена красным повтором.
  - `bash scripts/verify_antiplacebo.sh --scope spawn_agent` — rc 0, 1 барьер, 2 фикстуры, 2 предъявлены красным повтором.
- `python3 scripts/judges_policy.py resolve --repo . && test ! -d scripts/__pycache__` — rc 0; каталог отсутствует после проб и прямого запуска без принудительного `-B`.
- `bash scripts/check_spec_ready.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md`, `bash scripts/check_provodka.sh --grammar . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md`, `bash scripts/check_threat_model.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md` — каждый rc 0 (цепочка `&&` завершилась rc 0).
- `bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --catalog` — rc 0, `CELLS 53 STABS 25 PRODUCTION_RED 2`; `cat scripts/consumers.d/*.tsv | wc -l` — rc 0, 6.

## Карта классов

К-01: чисто — consumer и двери формы, rc 0 выше; вызов 2 объяснён средой.
К-02: н/п — узкая поправка среды, класс вне области вызова.
К-03: н/п — узкая поправка среды, класс вне области вызова.
К-04: чисто — diff зон между f857f6dc0 и OBJECT пуст, rc 0.
К-05: чисто — три добавленные команды запущены, rc 0.
К-06: н/п — узкая поправка среды, класс вне области вызова.
К-07: чисто — check_consumers с origin и внешним TMPDIR rc 0.
К-08: н/п — узкая поправка среды, класс вне области вызова.
К-09: н/п — узкая поправка среды, класс вне области вызова.
К-10: н/п — узкая поправка среды, класс вне области вызова.
К-11: н/п — узкая поправка среды, класс вне области вызова.
К-12: н/п — узкая поправка среды, класс вне области вызова.
К-13: н/п — узкая поправка среды, класс вне области вызова.
К-14: н/п — узкая поправка среды, класс вне области вызова.
К-15: чисто — census 6, rc 0.
К-16: чисто — git diff fe77241e0 87e4cdabb: только потребители и замер, класс риска неизменен.
К-17: н/п — узкая поправка среды, класс вне области вызова.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit246v2d` — rc 0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit246v2d	1219712eb1d6b8eaecaf1e472806e952402cc16a
critic	openai-codex/gpt-6.1-terra	allowed	Crit246v2d	1219712eb1d6b8eaecaf1e472806e952402cc16a
```

## Не проверено и что необходимо дальше

Полный `--repo .`, полный `--stabs` и независимый полный суд реализации не запускались: ограничение узкого вызова; результаты implementer не выдаются за личные. `done_contract.sh` и freeze не запускались. СОВЕТ contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md:76 — после freeze v2 для done необходим вердикт reviewer версии v2; сохраняются прочие штатные двери, включая полномочную уставную проводку. Этот accept касается только указанного OBJECT и не заменяет их.
