accept
OBJECT=3a44101a31d99d712a0462337f95cf0ec666293b
СУД: repo=dev-harness; предмет=234; фаза=impl-v4; роль=adversary; вызов=scoped по m3352 (a), повтор по 167 после обрыва среды; модель-план=openai-codex/gpt-6.1-terra (config/agent_models.json: adversary→advisor→gpt-terra); сессия=Adversary234g3; предыдущий=срыв среды без вердикта.

## Область и среда

Только дельта короткого профильного имени. Б-1..Б-3 ранее закрыты, вне повторной атаки. sourceCanon не объявлен в контракте 234; остатки с ловцом adversary в его НЕ ЗАЩИЩАЕТ не объявлены. Эффективная станционная judges.policy.testFinding=residual. Честность production как таковая — cognitive-only, ловец reviewer.

Изолированная собственная копия: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t4a24177f6/m`. После fetch `git switch -C wip/234/v4/adversary FETCH_HEAD` выдал OBJECT и родителей `50f3707909c2bb72106571b854298a55b61bb5a8 2f0a2fa09f9603ecb81bdc5a6d550acb34d5180c`. Вердиктная ветка `wip/234/adversary` создана заранее на том же OBJECT, выбрана перед записью вердикта. Никаких push. Все предметные испытания — один одноразовый clone OBJECT внутри `tmp/adversary234/clone` либо отдельный clone для узких дополнительных проб; окружение TMPDIR, ORCH_RESTART_MARKER и ORCH_MARK указывает внутрь scratch собственной копии. 085 запущена целиком только в клоне, не на станции. Кандидат и батарея в исходной копии не менялись.

## Честные свидетели

`python3 -B tmp/adversary234/witness.py` — собственный мир со свежими независимыми журналами station/mob/back, подлинные байты orch-tablo из OBJECT, Git/gh без сети, профильные repo из build.DASH и отдельный rename; rc 0:

```text
PHASE station RC 0
  бэкенд: ведёт сессия проекта Complior-back (журнал 0 мин назад) — станция поток не требует
  mob: ведёт сессия проекта Complior-mob (журнал 0 мин назад) — станция поток не требует
STDERR 
PHASE renamed RC 0
  бэкенд: ведёт сессия проекта Complior-back (журнал 0 мин назад) — станция поток не требует
  mob: ведёт сессия проекта Renamed (журнал 0 мин назад) — станция поток не требует
STDERR 
```

Станционные repo `a3ka/Complior-mob`, `a3ka/Complior-back`; изменённое mob repo `some-owner/Renamed`. Точный факт 175/2 п.4 для mob соблюдён на этом входе, префиксов owner нет.

## Батарея и адресные мутации

Во всех строках W = `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh`, cwd клона. Мутации заменяют единственное выражение `short_repo(CONFIG['projects'][key]['repo'])` в копии production, после каждой восстанавливаются исходные байты. Фактические команды всех пяти: W `--repo .`.

```text
W --repo .: rc 0
SHORT_PROFILE initial mob OK name='Renamed-mob'
SHORT_PROFILE initial back OK name='Renamed-back'
SHORT_PROFILE renamed mob OK name='Retitled-mob'
SHORT_PROFILE renamed back OK name='Retitled-back'
SHORT_PROFILE repo-only-rename OK
OK short-profile-name
KLETKI 40 KRASNYH 0
W --model: rc 0, KLETKI 40 KRASNYH 0
W --stabs: rc 0
LINK full-profile-name short-profile-name RED
LINK owner-profile-name short-profile-name RED
LINK literal-profile-name short-profile-name RED
STABY 22 SVJAZI 27 ZHIVYH 0
W --catalog: rc 0 (JSON-каталог)
W --sintaksis: rc 0
FORMAT 0 CATALOG 0 CELLS 40 STABS 22 LINKS 27
```

Ниже — сырой адресный вывод и число всех красных клеток, а не только адресной:

```text
(a) CONFIG['projects'][key]['repo'] — rc 1
SHORT_PROFILE initial mob RED name='some-owner/Renamed-mob'
SHORT_PROFILE initial back RED name='some-owner/Renamed-back'
SHORT_PROFILE renamed mob RED name='another-owner/Retitled-mob'
SHORT_PROFILE renamed back RED name='another-owner/Retitled-back'
SHORT_PROFILE repo-only-rename OK
RED short-profile-name
KLETKI 40 KRASNYH 1
(b) CONFIG['projects'][key]['repo'].split('/')[0] — rc 1
SHORT_PROFILE initial mob RED name='some-owner'
SHORT_PROFILE initial back RED name='some-owner'
SHORT_PROFILE renamed mob RED name='another-owner'
SHORT_PROFILE renamed back RED name='another-owner'
SHORT_PROFILE repo-only-rename OK
RED back-sessions-absent
RED short-profile-name
KLETKI 40 KRASNYH 2
(c) ('Complior-mob' if key == 'mob' else 'Complior-back') — rc 1
SHORT_PROFILE initial mob RED name='Complior-mob'
SHORT_PROFILE initial back RED name='Complior-back'
SHORT_PROFILE renamed mob RED name='Complior-mob'
SHORT_PROFILE renamed back RED name='Complior-back'
SHORT_PROFILE repo-only-rename RED
RED back-sessions-absent
RED short-profile-name
KLETKI 40 KRASNYH 2
(d) ('Renamed-mob' if key == 'mob' else 'Renamed-back') — rc 1
SHORT_PROFILE initial mob OK name='Renamed-mob'
SHORT_PROFILE initial back OK name='Renamed-back'
SHORT_PROFILE renamed mob RED name='Renamed-mob'
SHORT_PROFILE renamed back RED name='Renamed-back'
SHORT_PROFILE repo-only-rename RED
RED back-sessions-absent
RED short-profile-name
KLETKI 40 KRASNYH 2
(e) (short_repo(CONFIG['projects'][key]['repo']) if key == 'mob' else CONFIG['projects'][key]['repo']) — rc 1
SHORT_PROFILE initial mob OK name='Renamed-mob'
SHORT_PROFILE initial back RED name='some-owner/Renamed-back'
SHORT_PROFILE renamed mob OK name='Retitled-mob'
SHORT_PROFILE renamed back RED name='another-owner/Retitled-back'
SHORT_PROFILE repo-only-rename OK
RED short-profile-name
KLETKI 40 KRASNYH 1
```

Дополнительная адресная проба в отдельном клоне, `python3 -B tmp/adversary234/focused.py`, W `--repo . --cell short-profile-name`:

```text
MUTANT wrong-field RC 1
SHORT_PROFILE initial mob RED name='Renamed-back'
SHORT_PROFILE initial back RED name='Renamed-mob'
SHORT_PROFILE renamed mob RED name='Retitled-back'
SHORT_PROFILE renamed back RED name='Retitled-mob'
SHORT_PROFILE repo-only-rename OK
RED short-profile-name
KLETKI 1 KRASNYH 1
MUTANT command-missing RC 2
NOT_IMPLEMENTED: short-profile-name: DASHBOARD_SHORT_PROFILE_EXECUTION Traceback ...
FileNotFoundError: [Errno 2] No such file or directory: 'adversary234-missing-command'
MUTANT empty-name RC 1
SHORT_PROFILE initial mob RED name=None
SHORT_PROFILE initial back RED name=None
SHORT_PROFILE renamed mob RED name=None
SHORT_PROFILE renamed back RED name=None
SHORT_PROFILE repo-only-rename RED
RED short-profile-name
KLETKI 1 KRASNYH 1
```

Отсутствующая команда не засчитана успехом или пойманным содержательным нарушением; пустое имя — красное, а не ноль нарушений. Асимметричная мутация оставила правильную ветку mob работающей, а не сломала обе.

## Зависимый регресс на OBJECT в клоне

```text
bash fixtures/_krasnye_104.sh → rc 0; ИТОГ 104: rc=0
bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh → rc 0; KLETKI 245 KRASNYH 0
bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo . → rc 0 (без вывода)
bash fixtures/ops_server/orch_loop_997/probe.sh --cases → rc 0; 997 observed=34 mismatches=0
bash fixtures/_krasnye_080.sh → rc 0; стабы 9/9, диффпроба 9/9, честная часть 31/31
bash fixtures/_krasnye_074.sh → rc 0; итог 074: красных клеток=0 стабы=8/8
bash fixtures/ops_server/red_cikl_perezapuska_085.sh → rc 0
085: субъект .../tmp/adversary234/clone @ 3a44101a3
085: orch-loop b0654be2, orch-peak c68d2a62; режим full
стаб-пак: 46/46 поймано, диффпроба: 33/33
итог 085: красных=0, стабы=46/46, диффпроба=33/33
```

## Старая батарея 175

`bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --repo .` в том же клоне — rc 1, все 32 сценария KRASNO. Диагностический вывод отдельных фаз:

```text
175 demo_branch KRASNO pr=0/0 mob_facts=0 potok_mob=1 err='' rc=0
175 real_green KRASNO pr=1/1 mob_facts=0 potok_mob=1 err='' rc=0
175 multirow KRASNO pr=2/2 mob_facts=0 potok_mob=1 err='' rc=0
175 mob_session_zel_pr KRASNO pr=1/1 mob_facts=1 potok_mob=0 err='' rc=0
175 mob_granica_okna KRASNO pr=1/1 mob_facts=1 potok_mob=0 err='' rc=0
175 mob_za_granicej_okna KRASNO pr=1/1 mob_facts=0 potok_mob=1 err='' rc=0
175 dom_zhurnal_v_passwd KRASNO pr=1/1 mob_facts=1 potok_mob=0 err='' rc=0
175 mob_svezhij_i_starshij KRASNO pr=1/1 mob_facts=1 potok_mob=0 err='' rc=0
```

Остальные красные: demo_title, do_not_merge, real_red, not_demo_word, harness_demo, harness_real, upper_branch, lower_title, harness_title, harness_marker, harness_red, combined_demo, mob_session_krasny_pr, mob_bez_sessii, mob_pustoj_zhurnal, mob_stary_zhurnal, mob_tolko_prjamoj_zhurnal, mob_tolko_vlozhennyj_zhurnal, otlozhennaja_sessija, chuzhaja_sessija, dom_zhurnal_v_home, dom_zhurnal_nigde, dom_dublikat_kornej, mob_granica_minuty. Код старого оракула (`probe.py:221,421`) требует неизменную BACK_LINE `бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет`, тогда как профильный мир 234 допускает отсутствие журнала back; миграция старого оракула/ожидания мира — m3352 (b), не предмет этого scoped суда. Сам вывод 175 не раскладывает каждый из составных предикатов по причинам, поэтому не утверждается экспериментальное доказательство, что иных причин нет.

## Карта классов

К-01: н/п — двери вне scoped-дельты; карта ниже в грамматике lib_karta_sdachi.sh.
К-02: н/п — sourceCanon не объявлен, канон предмета в assignment m3352 (a).
К-03: чисто — свидетели frozen 175/2 п.4 и отдельный запуск старой батареи 175; миграция (b) вне вызова.
К-04: н/п — суд только дельты; production и проверка исходной копии не редактировались.
К-05: чисто — W --repo, --model, --stabs, --catalog, --sintaksis и зависимые регрессы с rc выше.
К-06: чисто — focused.py command-missing: rc 2, NOT_IMPLEMENTED.
К-07: чисто — W --repo . и --model оба rc 0, 40/40; реальный orch-tablo на приватных журналах.
К-08: чисто — пять адресных мутаций, каждая W --repo . rc 1; число клеток выше.
К-09: чисто — два потока, первая фаза и repo-only rename, оба значения предъявлены.
К-10: чисто — точные fact-строки станции и переименования в stdout независимого свидетеля.
К-11: чисто — ожидания short-profile-name установлены в памяти probe до вызова, собственный свидетель печатает реальный stdout.
К-12: чисто — W --sintaksis rc 0, FORMAT 0 CATALOG 0 CELLS 40 STABS 22 LINKS 27.
К-13: н/п — новая обработка секретов не входит в дельту.
К-14: чисто — оригинальное rsplit проходит реальный профиль и два переименования; модель W rc 0.
К-15: чисто — W --stabs 22/27 живых 0, W --sintaksis rc 0.
К-16: н/п — зоны реализации не изменялись, правка только вердикта.
К-17: н/п — контракт 234 объявляет архитектуру 188 неприменимой.

Проверка формы пути `bash scripts/check_verdict_karta.sh . verdicts/adversary/contracts-234-impl-v3.md` → rc 1:

```text
ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…: verdicts/adversary/contracts-234-impl-v3.md
```

Скрипт принимает исключительно путь critic, а не назначенный путь adversary; путь вердикта не переименовывался.

## Советы

- Миграция 175 — отдельный предмет m3352 (b): предъявить раздельные диагностики BACK_LINE и профильного мира; не выдавать 32 красных старой батареи за зелёный регресс.
