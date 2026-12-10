FAIL
OBJECT=83bdab3787e42fdda05589179a695e1f18b75637

СУД: repo=dev-harness; предмет=198; фаза=контракт v2 после ремонта Architect198d; роль=critic; вызов=2/2 (санкция R-0850 п.2); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit198d; модель-факт=openai-codex/gpt-6.1-terra; SHA=83bdab3787e42fdda05589179a695e1f18b75637; предыдущий=Crit198b FAIL К-01, 7e9f047c7; исключение=нет. Запись Crit198c до запуска опубликована в origin/wip/011/s1/orchestrator:HANDOFF.md; фактическое имя и независимость материализует оркестратор. Первый содержательный разбор прервался на К-01, поэтому здесь исследована оставшаяся дельта v2, а не переоткрыты прежние закрытые классы v1.

## Находки

БЛОКИРУЕТ contracts/198-modeli-tolko-v-reestre.md:436 — объявленный N/A для реестра без чужих семейств превращается в предметную красноту действующего CI-барьера.
ОБЯЗАТЕЛЬСТВО: конформный реестр без чужих семейств даёт именованный N/A-реестр с причиной и счётчиком, не падение и не ложное красное; перестановка реестра не краснит барьер. Это поведение самой поставляемой батареи-стража, не только недостаточность теста к честному production: Г-5 residual не разрешает неверный результат исполняемого предмета.
СОСТОЯНИЕ: в одноразовом клоне исходного OBJECT оставлено одно семейство models, все существующие тиры указывают на него для model и fallback; роли не меняются. Это конформная форма по :569–571 и явно названный сценарий :436–447. Никаких изменений кода.
НАБЛЮДЕНИЕ: действительный `--model` завершился rc 1, `door_foreign_from_registry КРАСНА`, `CELLS=30 FAILURES=1`, `NA-РЕЕСТР=6`. Новая клетка :701–715 требует ненулевую чужую модель, даже когда её по определению нет. Именованный N/A в других клетках не устраняет красноту. Полный вывод ниже.
ПРОИСХОЖДЕНИЕ: пропущен-ранее — содержательный проход v2 впервые после остановки К-01.
КЛАСС: К-09.
СВОЙСТВО ЗАКРЫТИЯ: на каждом конформном реестре без чужих семейств сам страж завершается без ложной красноты и фиксирует причину/счётчик N/A; положительный случай с действительно доступным другим семейством остаётся различающим.

БЛОКИРУЕТ contracts/198-modeli-tolko-v-reestre.md:545 — новая проза контракта снова закрепляет конкретный стаб за конкретной клеткой.
ОБЯЗАТЕЛЬСТВО: решение 3 `verdicts/arbitration/198-granica-zakrytiya-klassa.md` требует убрать из контракта назначения конкретных стабов клеткам/ветвям: исполняемая привязка принадлежит коду STAB_BIND, контракт несёт инварианты и rc-команды. То же прямо задано Н-39 и Г-6 политики 229.
СОСТОЯНИЕ: в дельте v2 после команды `--stabs` записано «новый стаб decoy_door_verdict_foreign_ok пойман клеткой door_verdict_foreign_fallback»; это текущая привязка, не просто число или историческое свидетельство.
НАБЛЮДЕНИЕ: контракт повторно создаёт прозаический источник назначения, прямо запрещённый действующим арбитражным решением; оговорка :386 о коде не отменяет назначения на :545.
ПРОИСХОЖДЕНИЕ: дельта.
КЛАСС: К-03.
СВОЙСТВО ЗАКРЫТИЯ: сохранить инвариант и rc-команду, а конкретную исполняемую привязку оставить исключительно в коде; не менять содержание проверки под видом редакционной правки.

СОВЕТ contracts/198-modeli-tolko-v-reestre.md:569 — остаток батареи при честном резолвере: замена `@gpt-terra` на эквивалентный буквальный `openai-codex/gpt-6.1-terra` в тире critic даёт одинаковую TSV настоящего `roles.ts`, но guard `--model` падает AssertionError ALIAS_UNRESOLVED. Новая клетка :701 безусловно преобразует literal в `@<literal>`; исходная форма прямо конформна по :89 и :569–571. По judges.policy.testFinding=residual замечание к тесту при честном production отнесено в очередь architect, ловец reviewer; это не заявляется самостоятельным блоком о продуктовой модели. Сырой прогон ниже.

## Карта классов

К-01: чисто — собственный `check_sdacha.sh ... --run` rc 0 (закрытие отказа Crit198b); precision rc 0.
К-02: чисто — слово R-0841 в `git show -s --format=%B c57acd11c 229e37ace`; задание и дельта контракта прочитаны.
К-03: блок — запрещённая арбитражем прозаическая привязка стаба.
К-04: чисто — ЗОНА и diff 229e37ace..83bdab378: только SDACHA и matrix в зоне architect; внесённый critic вердикт в critic-зоне.
К-05: чисто — команды приёмки :543–546 и matrix :501–511, лист rc 0.
К-06: чисто — matrix :34–40 и :104–130, явные rc при создании/пустой выборке; инфраструктурный отказ не выдавался за предметную красноту.
К-07: чисто — лист исполнил настоящие 6 дверей rc 0; matrix клонирует локальный Git и запускает настоящие 198/186/222/173, CI fetch-depth 0/fetch-tags true. Реальная CI-проводка ещё не выполнена.
К-08: чисто — собственная мутация удаления выбора чужого семейства: именованная клетка красна rc 1, честный сосед rc 0; --stabs вход листа rc 0.
К-09: блок — одно семейство даёт FAIL вместо N/A.
К-10: чисто — собственные пробы считывали rc и вывод, настоящая дверь и собственный N/A-счётчик; см. результаты.
К-11: чисто — `probe.py` oracle и `foreign_of`, 173 pinned 104/2 и 222 `model/fork_policy.json` (явный commit); см. Git-атаку. Для полного matrix тегового прогона см. ограничения.
К-12: чисто — входы `probe.py` и `matrix_reestra_198.sh`; Git вызывается настоящим бинарём, независимый python-оракул уже существовал.
К-13: н/п — новых секретов или вывода секретного значения в дельте нет.
К-14: чисто — для многосемейного соседа: собственная клетка rc 0; literal-сосед дал остаток теста, указан выше. Односемейный случай — блок К-09 как инвариант самого стража.
К-15: чисто — ast и filesystem rc 0: клетки 30, repo 12, привязки 18, файлы 19, верхний census 5; сдаточный лист rc 0.
К-16: чисто — риск указан :8–11, модель угроз и остатки прочитаны :580–659; границу Р2/Р3 v1 не переопределял.
К-17: н/п — новая работа есть батарея и CI-страж; продуктовая модель 188 не изменена, `check --base` не запускался.

## Выполненные проверки

- `git fetch origin wip/198/critic wip/198/architect main`, switch на OBJECT и сверка обоих origin refs — rc 0. `pre_judge.sh setup --repo "$PWD" --object 83bdab3787e42fdda05589179a695e1f18b75637 --subject 198 --role critic` — rc 0.
- В чистом `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` команда `bash scripts/check_sdacha.sh "$PWD" contracts/198-modeli-tolko-v-reestre.md --run` — rc 0, `СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=5)`, 602,40 с. Лист исполняет последовательно --model, --stabs, --repo, matrix, spec-ready и grammar; внутренний stdout дверей листом не показан, их отдельные выводы здесь не приписываются себе. Precision `bash scripts/check_precision_gate.sh "$PWD" contracts/198-modeli-tolko-v-reestre.md` — rc 0, `OK`.
- Ранее полученные оркестратором данные Crit198c: --stabs 18/18, precision 0 и контроль Git-discovery no_git rc 1 без ceiling / rc 2 с ceiling; не выдаются за свои отдельные запуски.
- `git show -s --format=%B c57acd11c 229e37ace 83bdab378` — rc 0: оба изменивших контракт коммита содержат дословную строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: contracts/198-modeli-tolko-v-reestre.md R-0841 «да V-0402: а — станции первым после паузы, РАЗРЕШИЛ-ВЛАДЕЛЕЦ на 186 v+1 и правку барьера 198»: правка барьера 198 — синтетическая чужая модель в c_door_verdict_foreign_fb`.
- AST/FS-счёт: 30 @cell, 12 REPO_CELLS, 18 STAB_BIND, 19 decoy-файлов, 5 верхнего census (python3, rc 0).

## Собственные атаки

Все опыты в `tmp/critic198-mutation`, самостоятельный `git clone` OBJECT, HOME/TMPDIR внутри копии; production scripts/roles.ts и scripts/check_sud_model.sh не менялись. Ни рабочее дерево автора, ни origin не изменялись.

1. Односемейный вход: `git -C "$PWD/tmp/critic198-mutation" restore config/agent_models.json`, затем Python читает JSON, выбирает `fam=sorted(d['models'])[0]`, оставляет `d['models']={fam:d['models'][fam]}` и для каждого `d['tiers'].values()` задаёт `model='@'+fam, fallback='@'+fam`, сохраняет JSON. Затем `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 bash "$PWD/tmp/critic198-mutation/fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh" --model` → rc 1. Вывод целиком:

```text
family fable
CELL door_broken_registry OK
CELL door_foreign_from_registry КРАСНА: чужая модель не выведена из реестра (в реестре нет модели другого семейства — семейства назначенных роли (fable) исчерпывают models) — вывод вернулся к primary судей либо литералу
CELL door_foreign_na_named OK
CELL door_foreign_na_named OK
CELL door_foreign_na_named OK
CELL door_no_role OK
CELL door_spawn_fallback_refused OK
CELL door_spawn_fallback_refused OK
CELL door_spawn_fallback_refused OK
CELL door_spawn_foreign_refused N/A-РЕЕСТР: в реестре нет модели другого семейства — семейства назначенных роли (fable) исчерпывают models
CELL door_spawn_foreign_refused OK
CELL door_spawn_primary OK
CELL door_stale_primary N/A-РЕЕСТР: в реестре одно семейство — перестановки primary нет
CELL door_swap_green N/A-РЕЕСТР: в реестре одно семейство — переставлять primary не на что
CELL door_verdict_fallback_flow OK
CELL door_verdict_fallback_flow OK
CELL door_verdict_fallback_flow OK
CELL door_verdict_foreign_fallback N/A-РЕЕСТР: в реестре нет модели другого семейства — семейства назначенных роли (fable) исчерпывают models
CELL gen_fallback_chain N/A-РЕЕСТР: в реестре меньше двух семейств — фолбек на иное семейство не построить
CELL gen_follows_registry OK
CELL overlay_registry_swap OK
CELL overlay_unknown_family OK
CELL pravila_delivered_ok OK
CELL pravila_missing_detected OK
CELL resolver_alias_unresolvable OK
CELL resolver_autofallback_toggle OK
CELL resolver_autofallback_toggle OK
CELL resolver_autofallback_toggle OK
CELL resolver_fallback_swap OK
CELL resolver_fallback_swap OK
CELL resolver_family_version_swap OK
CELL resolver_matrix_base OK
CELL resolver_model_empty OK
CELL resolver_plain_call_parity OK
CELL resolver_primary_swap N/A-РЕЕСТР: в реестре одно семейство — переставлять primary не на что
CELL resolver_registry_invalid OK
CELL resolver_registry_missing OK
CELL resolver_role_unknown OK
CELL resolver_root_foreign OK
CELL resolver_tier_missing OK
CELLS=30 FAILURES=1
NA-РЕЕСТР=6
```

2. Literal-сосед: в исходном клоне Python заменил только `tiers[roles['critic']]['model']` с `@gpt-terra` на текущее `models['gpt-terra']`. `node scripts/roles.ts --resolve-model critic --root <clone>` и с `--root "$PWD"` дали одинаково `apex-sol\topenai-codex/gpt-6.1-terra\tzai/glm-5.3\tfalse`, оба rc 0. Та же команда guard `--model` в clone → rc 1:

```text
CELL door_broken_registry OK
Traceback (most recent call last):
  File ".../modeli_tolko_v_reestre_198/probe.py", line 1764, in <module>
    sys.exit(main())
  File ".../modeli_tolko_v_reestre_198/probe.py", line 1727, in main
    CELLS[name](ctx)
  File ".../modeli_tolko_v_reestre_198/probe.py", line 712, in c_door_foreign_from_registry
    m, why = foreign_of(reg2, 'critic')
  File ".../modeli_tolko_v_reestre_198/probe.py", line 301, in foreign_of
    assert o[0] == 0, o
AssertionError: (1, 'ALIAS_UNRESOLVED')
```

3. Мутация существующей операции: в отдельной копии `probe.py` заменить единственное `if fam not in own_fams and mid not in own:` на `if False:`; через `runpy.run_path`, `build_ctx` вызвать `CELLS['door_foreign_from_registry'](ctx)`, вернуть rc 1 при False. Результат:

```text
CELL door_foreign_from_registry КРАСНА: чужая модель не выведена из реестра (в реестре нет модели другого семейства — семейства назначенных роли (gpt-terra) исчерпывают models) — вывод вернулся к primary судей либо литералу
CELL_RESULT False
```

После восстановления probe.py та же команда на честном исходном реестре → rc 0:

```text
CELL door_foreign_from_registry OK
CELL door_foreign_from_registry OK
CELL door_foreign_from_registry OK
CELL door_foreign_from_registry OK
CELL_RESULT True
```

4. Git/ref: source 173 — точный `frozen/contracts/104/2:scripts/check_sud_model.sh`, 222 — commit в `model/fork_policy.json`, не поиск последнего тега. В клоне HEAD OBJECT, `frozen/contracts/104/2=745d45f8941841964f69da375a73e9c867825d10`; Python `subprocess.run(['bash','fixtures/workshop_project/sud_model_173/red_sud_model_173.sh','--model'], capture_output=True)` до и после добавления реальных тегов `frozen/contracts/173/999` и `frozen/contracts/999/999` на HEAD, неизменный pin: оба rc 0, stdout byte-identical SHA256 `83d6b7e3d52cfc84954cd2e96f4403d6e02b0ed501f06d798dd1568ed5ae90bc`, stderr пуст, эффект — все 19 именных клеток ZELENO. Сырой stdout каждого запуска:

```text
173 spawn_bare_opus ZELENO
173 spawn_bare_glm ZELENO
173 verdict_bare_primary ZELENO
173 verdict_bare_fallback ZELENO
173 verdict_bare_glm ZELENO
173 dynamic_bare_opus ZELENO
173 spawn_prefixed ZELENO
173 verdict_prefixed ZELENO
173 fallback_prefixed ZELENO
173 spawn_wrong_version ZELENO
173 spawn_foreign_provider ZELENO
173 verdict_wrong_version ZELENO
173 verdict_foreign_provider ZELENO
173 fallback_wrong_version ZELENO
173 fallback_foreign_provider ZELENO
173 spawn_suffix_bare ZELENO
173 verdict_suffix_bare_primary ZELENO
173 verdict_suffix_bare_fallback ZELENO
173 verdict_fallback_tail_fragment ZELENO
```

Затем на восстановленном конфиге та же процедура для 198 `--model`: до и после добавления собственного `frozen/contracts/198/999` на HEAD (чужой 999/999 уже присутствует), frozen/198/1 неизменен `c2d63cb9f78f48c311d190b3fdcb7af8598c20bb`: оба rc 0, stderr пуст, stdout побайтно одинаков, итог `CELLS=30 FAILURES=0`, `NA-РЕЕСТР=0`. Это пробы --model, не полный сравнительный прогон matrix по тегам; не заявляю его выполнение. Равнодатный сосед 223 к точно именованному pin 104/2 не относится и здесь отдельно не проверялся.

## Граница и дальнейший маршрут

CI-матрица ещё не добавлена в `registry/ci-steps.tsv`; предложенный локальный clone не требует сети, Git history/tags в имеющемся CI checkout загружаются `fetch-depth: 0`, `fetch-tags: true`. Замер веса и проводка за orchestrator, не объявлены выполненными. Freeze сейчас запрещён по блокам; кроме их решения нужны обязательный действительный critic accept на точном кандидате, учёт фактической сессии/модели и обычные машинные условия freeze. Разрешение R-0841 для изменений контракта уже присутствует в двух изменяющих коммитах; нового разрешения владельца только ради исправления батареи без смены обязательства не предполагаю. Поскольку исчерпан предел 2/2 с FAIL, оркестратор фиксирует позицию автора по блокам и запускает предусмотренный политикой арбитраж о конечной границе; сам арбитраж accept не заменяет.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit198d` → rc 0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit198d	83bdab3787e42fdda05589179a695e1f18b75637
critic	openai-codex/gpt-6.1-terra	allowed	Crit198d	83bdab3787e42fdda05589179a695e1f18b75637
```

`bash scripts/check_charter.sh` — rc 1: оба изменяющих 198 коммита признаны разрешёнными; также обнаружены исторические нарушения других предметов, например contracts/242 в 9a5b7620; их к дельте 198 не отношу.
