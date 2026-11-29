# СДАЧА 122 v7 — command-witness, не GHA success

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-122-v6.md

Вход — пакет m2713/m2721 d50882a7d5f881ac20171b51130c2dcaa10bc4e7b187e8796189d7098b754056; baseline 5e63cc346f24a954b0a94aa65b217f065ab56198. Это новая редакция существующего 122, а не исправительный круг старой схемы корней. Предыдущий accept Crit122V6e и арбитражная граница v6 сохраняются. Production не меняется: реализация позже в ci_preflight.sh. Контракт намеренно НЕ закоммичен архитектором: его уставный коммит с дословной строкой владельца выполняет ведущая сессия. Двери здесь судят рабочее дерево; это не предмет платного критика до owner-authorized коммита.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md · 0 · 0
- spec_ready · bash scripts/check_spec_ready.sh . contracts/122-ci-proekta.md · 0 · 0
- precision-gate · bash scripts/check_precision_gate.sh . contracts/122-ci-proekta.md · 0 · 0
- provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/122-ci-proekta.md · 0 · 0
- threat-model · bash scripts/check_threat_model.sh . contracts/122-ci-proekta.md · 0 · 0
- батарея model · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model · 0 · 0
- батарея stabs · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- батарея repo honest-red · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . · 1 · 1
- witness model · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- witness repo honest-red · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7 · 1 · 1
- корни repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell r12 · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше; рабочий некоммиченный текст, коммит отложен по прямому заданию; до коммита критика не вызывать · - · -
- К-02 · чисто · вход: критерии 1–8 пакета, таблица CASES witness_probe.py; sourceHead не выдан за GHA execution checkout; полный real workflow прочитан gh api на c5f6a522 · - · -
- К-03 · чисто · вход: прежние 74/ROOTS122 и поздние origin/repeated-context когорты не изменены; 083/124/195/196/197/207 не правятся; Frontier Ж сохранён · - · -
- К-04 · чисто · вход: только contracts/122-ci-proekta.md и fixtures/workshop_project/ci_proekta_122/; канон/схема потребляются моделью и публичной батареей; production только ci_preflight.sh · - · -
- К-05 · чисто · вход: Приёмка v7, CLI w7/model/stabs/repo/pre_critic/check_sdacha с ожидаемыми rc · - · -
- К-06 · чисто · вход: неизвестный новый CLI текущего субъекта — адресный honest-red, не ошибка среды; invalid control/якорь стаба — rc2; local rc2 команды — witness-local-failure rc1 · - · -
- К-07 · чисто · вход: w7 --model реально исполняет bash/python/git в собственном checkout, production вызывается без достройки моделью; schema/canon — данные формата, не код-оракул · - · -
- К-08 · чисто · вход: STABS в witness_probe.py, удаление/замена существующих операций модели; control и мутация исполняются отдельно для каждого входа · - · -
- К-09 · чисто · вход: CASES покрывает strict JSON/typed sources/coverage/drift/isolation/checkout/local failure/whole-source declarations; station допускается точным каноном, не именем job · - · -
- К-10 · чисто · вход: proof-backend/proof-runtime-r0 несут реальные BASE/HEAD/git identity; RESULT полностью структурно сверяется, а один маркер без эффекта красен · - · -
- К-11 · чисто · вход: expected_steps/source bytes/refs/obligation pointers/rc снимаются до subprocess, код модели не импортируется как ожидание · - · -
- К-12 · чисто · вход: стандартные PyYAML/jsonschema и побайтовый канон run; формат не судится набором самописных предикатов; profile_resolver настоящий · - · -
- К-13 · чисто · вход: полный stdout/stderr допускает только самостоятельную строку маркера/причины; PLAN запрещает inline values; auth/PG credentials не argv, evidence — только digest · - · -
- К-14 · чисто · вход: honest/relocated/explicit-head/publisher-require/arch-context/variable/read-auth/pg18; legacy-token — сохранённый честный отказ; provider down/truncated не уменьшает local набор · - · -
- К-15 · чисто · вход: --census и независимый AST-подсчёт CASES/STABS; исторические числа v6 не присваиваются v7 · - · -
- К-16 · чисто · вход: обычный механизм CI как frozen122/6, не механизм авторизации; доверие поставщику среды и реальные required/PR checkout вынесены в НЕ ЗАЩИЩАЕТ v7 · - · -
- К-17 · н/п · инфраструктурный 122, продуктовая модель 188 не меняется · - · -

## Дельта

- К-02 · канон/инструмент · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-07 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-10 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- К-11 · канон/инструмент · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-16 · канон/инструмент · bash scripts/check_threat_model.sh . contracts/122-ci-proekta.md · 0 · 0

## Граница доказательства

Батарея не моделирует содержательную верность ci_scope.py или run_backend_ci.py: toy-команды проверяют происхождение локального исполнения и env, provider недоступен/усечён — полный набор остаётся обязательным. Настоящий продукт, PostgreSQL/Docker, GitHub required, action execution и публикация НЕ прогоняются. gh/psql в мирах — явные fixture-провайдеры. Дескриптор disposable-среды не доказывает право собственности сам на себя: поставщик уполномочен, psql проверяет actual version. Точное совпадение station-run — намеренно узкий канон увиденного workflow, не обещание вычислять произвольные GHA/runner команды. Канон arch precheck — NOT_RUN; сам lane arch не разрешено пропустить.

Новые числа и сырой вывод прогонов — в докладе архитектора. До реализации полная repo-дверь намеренно rc1 только по w7; после реализации implementer обязан перевести repo honest-red строки в production rc0 и предъявить весь регресс. Маркер не даёт freeze/merge/done, consumer124 не правится. Общий NABLIUDENIA_ARCHITECT.md вне зоны и не дописывается в wip; процессные наблюдения передаются Main для отдельной записи в main.
