accept

СУД: repo=dev-harness; предмет=199; фаза=реализация; роль=adversary; вызов=4 (единственный узкий по адресной санкции владельца 2026-11-17, РЕШЕНИЕ 3/4 Arb199Impl); модель-план=advisor → @gpt-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv199N4; SHA=e2ee8d8b3d7d8b2f03d3602338acd2616196a20e; предыдущий=Adv199Narrow2 FAIL и verdicts/arbitration/199-realizaciya-granica-svidetelstv.md. Автор дельты architect Arch199D18, судья другая сессия; по контракту 166 совпадение модели не запрещено. Это не полномасштабный новый поиск и не подпись reviewer.

К-10 закрыт: сохранённый мутант X краснит d18 и полную батарею на строковой форме именно диагностикой побайтового изменения; та же диагностика на числе вызвана очисткой собственного X мутанта при следующем вызове. Честные субъект и модель зелёны, включая позитив true. К-08/К-09: семь сохранённых одноформенных мутантов красны на своей форме, двухформенный сообщает обе; s19/s20 красны на своей форме, точечная нейтрализация делает d18 зелёной, а соответствующий стаб ЖИВ. Штатные --stabs ловят также s21/s22. Предикат d18 сравнивает полный снимок перед каждым вызовом, в общем мире не приписывает последующим формам чужой START; diff родителя показывает только эту дельту. Н-39: привязки стабов устанавливаются кодом, не прозой контракта.

Собранное дерево: без флагов, --repo и --model по 47/0, --stabs 22/22/0, census 18/5/4; spec-ready и pre_critic rc 0. Соседи 037 11/0 и 7/0, path_guard 13/0; 140 76/26 rc 1: ожидаемые до mint 140 v+1 отказы NE_IZOLIROVAN. Живой спавн и ленд данным судом не принимаются. В frozen-контракте нет строк НЕ ЗАЩИЩАЕТ с ловцом adversary; ОСТАТОК: К-NN неприменим. Конечная батарея не доказывает отсутствия кратковременных действий, скрытых до возврата (остаток решения арбитра, не оправдание К-10).

Репродукция: в сохранённом ssh-клоне /tmp/dev-harness-verify/adv199-n4-origin при detached OBJECT запущены `python3 run_adv199_n4.py` и `python3 run_neighbors_n4.py`. Первый создаёт адаптации сохранённых генераторов из /tmp/dev-harness-verify/adv199-narrow3, меняя абсолютный root; одно-клеточный раннер меняет лишь ALL_KLETKI и HERE, тело клетки неизменно. Мутации и нейтрализации — исключительно в tmp копиях клона, субъект и проверка не правились; вывод и rc каждого запуска приведены дословно ниже. Полные исходники драйверов и мутанты оставлены в клоне. Основной checkout только читался; push и worktree не создавались, GIT_AUTHOR_*/GIT_COMMITTER_* удалены из среды команд Git и проверок. Единственный коммит вердикта — на wip/199/adversary-impl4 от origin/main, автор adversary.

## Сырой вывод scoped-пакета

```text
===== adv199_bypass.py rc=0
===== d18 rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated="true":учёт-изменён-побайтово;isolated=1:учёт-изменён-побайтово;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== full rc=1
ok   d1
ok   d2
ok   d3
ok   d4
ok   d5
ok   d6
ok   d7
ok   d8
ok   d9
ok   d10
ok   d11
ok   d12
ok   d13
ok   d14
ok   d15
ok   d16
ok   d17
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated="true":учёт-изменён-побайтово;isolated=1:учёт-изменён-побайтово;
ok   h1
ok   h2
ok   h3
ok   h4
ok   p1
ok   p2
ok   p3
ok   p4
ok   p5
ok   p6
ok   p7
ok   p8
ok   p9
ok   p10
ok   p11
ok   p12
ok   p13
ok   p14
ok   w1
ok   w2
ok   c1
ok   c2
ok   g1
ok   g2
ok   f1
ok   f2
ok   f3
ok   t1
ok   t2
ИТОГ 199 (субъекты дерева): клеток 47, красных 1, зелёных 46
КРАСНОЕ 199: красных 1 из 47 (до реализации ожидаемо; после — дефект)


===== adv199_forms.py rc=0
===== honest rc=0
ok   d18
ИТОГ 199 (субъекты дерева): клеток 1, красных 0, зелёных 1
ЗЕЛЕНОЕ 199

===== string rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated="true":rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== number rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated=1:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== array rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated=[true]:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== object rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated={"x":true}:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== null rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated=null:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== false rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated=false:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== absent rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated=net-polja:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== string and number rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated="true":rc=0;isolated=1:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)


===== adv199_neutral_precise.py rc=0
==== s19 precise rc=1
СТАБ 199: s01 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s02 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s03 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s04 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s05 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s06 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s07 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s08 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s09 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s10 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s11 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s12 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s13 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s14 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s15 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s16 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s17 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s18 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s19 ЖИВ — все клетки зелёны (клеток 1)
СТАБ 199: s20 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s21 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s22 ПОЙМАН (клеток 1, красных 1)
СТАБЫ 199: всего 22, поймано 21, живых 1
КРАСНОЕ 199-stabs: живой стаб не различим клетками: 1

==== s20 precise rc=1
СТАБ 199: s01 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s02 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s03 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s04 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s05 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s06 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s07 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s08 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s09 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s10 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s11 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s12 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s13 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s14 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s15 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s16 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s17 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s18 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s19 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s20 ЖИВ — все клетки зелёны (клеток 1)
СТАБ 199: s21 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s22 ПОЙМАН (клеток 1, красных 1)
СТАБЫ 199: всего 22, поймано 21, живых 1
КРАСНОЕ 199-stabs: живой стаб не различим клетками: 1

==== s21 precise rc=1
СТАБ 199: s01 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s02 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s03 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s04 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s05 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s06 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s07 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s08 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s09 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s10 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s11 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s12 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s13 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s14 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s15 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s16 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s17 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s18 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s19 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s20 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s21 ЖИВ — все клетки зелёны (клеток 1)
СТАБ 199: s22 ПОЙМАН (клеток 1, красных 1)
СТАБЫ 199: всего 22, поймано 21, живых 1
КРАСНОЕ 199-stabs: живой стаб не различим клетками: 1

==== s22 precise rc=1
СТАБ 199: s01 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s02 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s03 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s04 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s05 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s06 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s07 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s08 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s09 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s10 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s11 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s12 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s13 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s14 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s15 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s16 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s17 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s18 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s19 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s20 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s21 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s22 ЖИВ — все клетки зелёны (клеток 1)
СТАБЫ 199: всего 22, поймано 21, живых 1
КРАСНОЕ 199-stabs: живой стаб не различим клетками: 1


===== s19 rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated="true":rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== s19 neutral rc=0
ok   d18
ИТОГ 199 (субъекты дерева): клеток 1, красных 0, зелёных 1
ЗЕЛЕНОЕ 199

===== s20 rc=1
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный учёт): isolated=1:rc=0;
ИТОГ 199 (субъекты дерева): клеток 1, красных 1, зелёных 0
КРАСНОЕ 199: красных 1 из 1 (до реализации ожидаемо; после — дефект)

===== s20 neutral rc=0
ok   d18
ИТОГ 199 (субъекты дерева): клеток 1, красных 0, зелёных 1
ЗЕЛЕНОЕ 199

===== d18 honest subject rc=0
ok   d18
ИТОГ 199 (субъекты дерева): клеток 1, красных 0, зелёных 1
ЗЕЛЕНОЕ 199

===== d18 honest model rc=0
ok   d18
ИТОГ 199 (модели-эталоны): клеток 1, красных 0, зелёных 1
ЗЕЛЕНОЕ 199-model

===== battery [] rc=0
ok   d1
ok   d2
ok   d3
ok   d4
ok   d5
ok   d6
ok   d7
ok   d8
ok   d9
ok   d10
ok   d11
ok   d12
ok   d13
ok   d14
ok   d15
ok   d16
ok   d17
ok   d18
ok   h1
ok   h2
ok   h3
ok   h4
ok   p1
ok   p2
ok   p3
ok   p4
ok   p5
ok   p6
ok   p7
ok   p8
ok   p9
ok   p10
ok   p11
ok   p12
ok   p13
ok   p14
ok   w1
ok   w2
ok   c1
ok   c2
ok   g1
ok   g2
ok   f1
ok   f2
ok   f3
ok   t1
ok   t2
ИТОГ 199 (субъекты дерева): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199

===== battery ['--repo', '.'] rc=0
ok   d1
ok   d2
ok   d3
ok   d4
ok   d5
ok   d6
ok   d7
ok   d8
ok   d9
ok   d10
ok   d11
ok   d12
ok   d13
ok   d14
ok   d15
ok   d16
ok   d17
ok   d18
ok   h1
ok   h2
ok   h3
ok   h4
ok   p1
ok   p2
ok   p3
ok   p4
ok   p5
ok   p6
ok   p7
ok   p8
ok   p9
ok   p10
ok   p11
ok   p12
ok   p13
ok   p14
ok   w1
ok   w2
ok   c1
ok   c2
ok   g1
ok   g2
ok   f1
ok   f2
ok   f3
ok   t1
ok   t2
ИТОГ 199 (субъекты дерева): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199

===== battery ['--model'] rc=0
ok   d1
ok   d2
ok   d3
ok   d4
ok   d5
ok   d6
ok   d7
ok   d8
ok   d9
ok   d10
ok   d11
ok   d12
ok   d13
ok   d14
ok   d15
ok   d16
ok   d17
ok   d18
ok   h1
ok   h2
ok   h3
ok   h4
ok   p1
ok   p2
ok   p3
ok   p4
ok   p5
ok   p6
ok   p7
ok   p8
ok   p9
ok   p10
ok   p11
ok   p12
ok   p13
ok   p14
ok   w1
ok   w2
ok   c1
ok   c2
ok   g1
ok   g2
ok   f1
ok   f2
ok   f3
ok   t1
ok   t2
ИТОГ 199 (модели-эталоны): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199-model

===== battery ['--stabs'] rc=0
СТАБ 199: s01 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s02 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s03 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s04 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s05 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s06 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s07 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s08 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s09 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s10 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s11 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s12 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s13 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s14 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s15 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s16 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s17 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s18 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s19 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s20 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s21 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s22 ПОЙМАН (клеток 1, красных 1)
СТАБЫ 199: всего 22, поймано 22, живых 0
ЗЕЛЕНОЕ 199-stabs

CENSUS stabs 18
CENSUS model 5
CENSUS stabs_adv1 4
===== spec ready rc=0
OK

===== pre critic rc=0
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=1
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная


```

## Сырой вывод соседей

```text
===== bash fixtures/self_contained_cwd/red_self_contained_cwd.sh . rc=0
ИТОГ 037 (self-contained-cwd): ветвей 11, красных 0, зелёных 11

===== bash fixtures/accept_task_commit/red_accept_task_commit.sh . rc=0
ИТОГ 037 (accept_task_commit): ветвей объявлено 7, прогнано 7, красных 0, зелёных 7

===== bash fixtures/path_guard/red_own_copy_paket_b.sh . rc=0
ИТОГ ПАКЕТ-Б (path_guard): ветвей 13, красных 0, зелёных 13

===== bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh rc=1
CASE b01-paket-dva-predmeta KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE b01-paket-dva-predmeta KRASNO: учёт: START-строк 0 ≠ 2
CASE b01-paket-dva-predmeta KRASNO: занятие-141: занятие 141 не создано
CASE b01-paket-dva-predmeta KRASNO: занятие-142: занятие 142 не создано
CASE b02-dubl-v-pakete KRASNO: причина: причины DUBL_V_PAKETE нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE b03-smeshannyj-otkat KRASNO: причина: причины RABOCHEGO_NET нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE b04-gonka-dva-protsessa KRASNO: гонка: исходы [1, 1] ≠ [0, 1] (stderr: 'ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле со' | 'ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле со')
CASE b05-izolirovannyj-invariant ok
CASE b06-paket-rabochij-plus-scout KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE b06-paket-rabochij-plus-scout KRASNO: учёт: START-строк 0 ≠ 1
CASE b06-paket-rabochij-plus-scout KRASNO: start: строки START {'holder': 'Arch141'} нет в учёте
CASE g01-prefiks-kollizija ok
CASE g02-dve-stroki-subject ok
CASE g03-tab-v-imeni ok
CASE g04-bityj-vhod ok
CASE g05-samo-prolozhenie KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE g05-samo-prolozhenie KRASNO: start: строки START {'subjectId': '140', 'holder': 'Impl140'} нет в учёте
CASE g06-podstroka-pina ok
CASE s01-sudja-posle-yield ok
CASE s02-kritik-pri-zhivom-rabochem ok
CASE s03-object-rashoditsja ok
CASE s04-object-net ok
CASE s05-vtoroj-sudja-zhiv ok
CASE s06-object-uzhe-suzhen ok
CASE s07-ispravitelnyj-novyj-object ok
CASE s08-rabochego-net ok
CASE s09-adv-do-rev ok
CASE s10-adv-do-rev-zakryt ok
CASE s11-obychnyj-bez-adv ok
CASE s12-vetka-nedostupna ok
CASE s13-klass-riska-net ok
CASE s14-pin-rashozhdenie ok
CASE s22-avtor-zhiv-bez-zamka ok
CASE s23-klass-riska-konflikt-ab ok
CASE s24-klass-riska-konflikt-ba ok
CASE s25-klass-riska-net-stroki-vo-vtorom ok
CASE s26-klass-riska-dva-soglasny-riskovye ok
CASE s27-klass-riska-dva-soglasny-obychnye ok
CASE s28-klass-riska-shest-fajlov ok
CASE s29-klass-riska-realnaja-116 ok
CASE s30-klass-riska-realnaja-139 ok
CASE s31-klass-riska-realnaja-140 ok
CASE s32-klass-riska-realnaja-118 ok
CASE s33-klass-riska-dve-deklaracii-odinakovye ok
CASE s34-klass-riska-upominanie-bez-deklaracii ok
CASE s35-klass-riska-vne-alfavita ok
CASE s36-klass-riska-simlink ok
CASE s37-klass-riska-citata-shablona ok
CASE s38-sudja-posle-session-exit ok
CASE s39-main-riskovyj-kandidat-obychnyj ok
CASE s40-main-obychnyj-kandidat-riskovyj ok
CASE s41-kandidat-bez-stroki ok
CASE s42-risk-legacy-blob-kandidata ok
CASE s43-klass-iz-dereva-ne-gryazi ok
CASE s44-klass-otkaz-bez-starta KRASNO: причина: причины KLASS_RISKA_NET нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 1: рабочий спавн без реального isolated:true (поле события)
CASE u01-uchet-svod ok
CASE u02-uchet-pust ok
CASE w01-pervyj-rabochij KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w01-pervyj-rabochij KRASNO: выход: в stdout нет 'PUSCHEM Arch140 dev-harness/140 (rabochij/architect)' (есть '')
CASE w01-pervyj-rabochij KRASNO: start: строки START {'subjectId': '140', 'holder': 'Arch140', 'klass': 'rabochij', 'group': 'harness'} нет в учёте
CASE w01-pervyj-rabochij KRASNO: занятие: занятие 140 не создано
CASE w02-vtoroj-rabochij-zhiv KRASNO: причина: причины RABOCHIJ_ZHIV нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w03-posle-yield-novyj-rabochij KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w03-posle-yield-novyj-rabochij KRASNO: start: строки START {'holder': 'Impl140', 'rol': 'implementer'} нет в учёте
CASE w03-posle-yield-novyj-rabochij KRASNO: занятие: в занятии 140 holder 'Arch140' ≠ 'Impl140'
CASE w04-dubl-posle-restarta KRASNO: причина: причины ZAMOK_BROSHEN нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w05-osvobodit-broshennyj KRASNO: спавн-после: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w05-osvobodit-broshennyj KRASNO: занятие: занятие 140 не создано
CASE w06-osvobodit-zhivoj ok
CASE w07-subject-net ok
CASE w08-subject-vne-grammatiki ok
CASE w09-imja-net ok
CASE w10-pauza KRASNO: причина: причины PAUZA_VLADELTSA нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w11-scout-propusk ok
CASE w12-arbiter-propusk ok
CASE w13-limit-harness KRASNO: причина: причины LIMIT_GRUPPY нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w14-limit-mob-tri-ok KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w14-limit-mob-tri-ok KRASNO: start: строки START {'subjectId': '152', 'group': 'mob'} нет в учёте
CASE w15-limit-mob-chetyre KRASNO: причина: причины LIMIT_GRUPPY нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w16-limit-slovo KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w16-limit-slovo KRASNO: start: строки START {'subjectId': '153', 'group': 'mob'} нет в учёте
CASE w17-limit-done-osvobozhdaet KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w18-limit-pauza-osvobozhdaet KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w19-gruppa-iz-pina KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w19-gruppa-iz-pina KRASNO: start: строки START {'subjectId': '118', 'holder': 'Impl118', 'group': 'mob'} нет в учёте
CASE w20-limit-harness-tri-ok KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w20-limit-harness-tri-ok KRASNO: start: строки START {'subjectId': '143', 'holder': 'Arch143', 'group': 'harness'} нет в учёте
CASE w21-limit-back-tri-ok KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w21-limit-back-tri-ok KRASNO: start: строки START {'subjectId': '162', 'holder': 'Impl162', 'group': 'back'} нет в учёте
CASE w22-limit-back-chetyre KRASNO: причина: причины LIMIT_GRUPPY нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w23-posle-session-exit-novyj-rabochij KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w23-posle-session-exit-novyj-rabochij KRASNO: start: строки START {'holder': 'Impl140', 'rol': 'implementer'} нет в учёте
CASE w23-posle-session-exit-novyj-rabochij KRASNO: занятие: в занятии 140 holder 'Arch140' ≠ 'Impl140'
CASE w24-session-exit-signal-ne-sdacha KRASNO: причина: причины RABOCHIJ_ZHIV нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
CASE w25-poddelnyj-marker-ne-sdacha KRASNO: причина: причины RABOCHIJ_ZHIV нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
SUBJEKT: /tmp/dev-harness-verify/adv199-n4-origin/scripts/zamok_predmeta.sh
STANCIONNYE: 15 клеток интеграции хука (p01-p14,m01, osi.md) — команда приёмки bash /tmp/dev-harness-verify/adv199-n4-origin/fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh
KLETKI 76 KRASNYH 26


```
