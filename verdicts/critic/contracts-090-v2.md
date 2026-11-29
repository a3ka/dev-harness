accept
OBJECT=95abc89ab4564c4c255c5dda91fcb38b1acbbc5c
СУД: repo=dev-harness; предмет=090; фаза=v2; роль=critic; вызов=2/2 (исправительный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit090v2b; SHA=95abc89ab4564c4c255c5dda91fcb38b1acbbc5c; предыдущий=FAIL e273cd7997d412d0bc247a9eaa81937e08a83491; исключение=нет

## Область и вывод

Исправительный суд двух блоков формы и дельты 090/1 → v2, без повторного суда frozen. Оба блока К-01 закрыты: `contracts/090-fix-orch-peak-home-install-safe-dir.md:4-7` содержит ссылку СДАЧА и блок ПРЕДПОСЫЛКИ; обе действительные двери прошли, включая выполнение листа. Новых проверочных предикатов и мутаций исправления нет. Лист `fixtures/fix_090_orch_peak_home/SDACHA.md:3-15` не объявляет миграцию выполненной и не ставит зависящий от неё агрегатор в текущие двери.

Сверен diff `frozen/contracts/090/1^{commit}` (6a4bb8cacdaed7d4c4ec50141928d96c765708fe) → OBJECT: два прежних вхождения имени заменены, остатка ORCH_MARK нет, ложных замен не обнаружено; критерий, ЗОНА и ПРОВОДКА не изменены, класс риска не добавлен и не изменён. Контракт 234, полученный из `wip/234/architect` (fdc41792f703478b684508bd5fa9a4087620e3fa), пункт 5 и совместимость, задаёт ORCH_RESTART_MARKER, прежний default, отсутствие alias/fallback и миграцию implementer после freeze и ленда 231/228. Сужения прежних критериев не обнаружено. Фактическая модель и независимость подлежат сверке оркестратором по трейсу до материализации.

## Карта классов

К-01: чисто — вход: исправительная дельта и успешные pre_critic, check_sdacha --run, rc 0 ниже.
К-02: чисто — вход: diff frozen/1 → OBJECT и контракт 234 fdc41792f, пункт 5 и совместимость.
К-03: чисто — вход: diff frozen/1 → OBJECT; П1–П3 и прежняя граница сохранены.
К-04: чисто — вход: diff frozen/1 → OBJECT, лист внутри существующей зоны architect fixtures/fix_090_orch_peak_home/.
К-05: чисто — вход: diff frozen/1 → OBJECT, приёмочные команды не изменены.
К-06: н/п — исправление не вводит исполняемых механизмов.
К-07: н/п — миграция относится к будущей реализации 234, текущий лист не заявляет её выполненной.
К-08: н/п — исправление не вводит проверочный код и предикаты.
К-09: н/п — грамматика конформных входов батареи не меняется.
К-10: н/п — новый оракул не вводится.
К-11: н/п — новый свидетель не вводится.
К-12: чисто — вход: существующие инструменты pre_critic и check_sdacha исполняют проверки формы, rc 0 ниже.
К-13: н/п — новые секреты не вводятся.
К-14: н/п — новых запрещающих предикатов нет.
К-15: чисто — вход: diff frozen/1 → OBJECT и git grep имени, результаты ниже; runner сообщает двери=8 карта=17/17 дельта=2.
К-16: н/п — класс риска и граница frozen не изменены документальной дельтой.
К-17: н/п — для данного станционного doc-v+1 продуктовая модель 188 не объявлена.

## Сырые результаты

Теги: `git fetch origin 'refs/tags/frozen/contracts/090/*:refs/tags/frozen/contracts/090/*' --force` rc 0:
```
From ssh://github.com/a3ka/dev-harness
 t [tag update]          frozen/contracts/090/1 -> frozen/contracts/090/1
```

`git grep -n ORCH_MARK HEAD -- contracts/090-fix-orch-peak-home-install-safe-dir.md`: вывода нет, rc 1. `git grep -n ORCH_RESTART_MARKER HEAD -- contracts/090-fix-orch-peak-home-install-safe-dir.md`, rc 0:
```
HEAD:contracts/090-fix-orch-peak-home-install-safe-dir.md:88:(`ORCH_REPO`/`ORCH_STATE`/`ORCH_RESTART_MARKER`/`ORCH_LOG`/… — все переопределяемы). По 234 единственное ENV-имя маркера — `ORCH_RESTART_MARKER`, прежний default пути сохранён; входы клеток и производный оракул мигрируют на это имя без alias/fallback и без снятия проверок П1–П3 и регрессионной границы. Клетка,
HEAD:contracts/090-fix-orch-peak-home-install-safe-dir.md:131:`ORCH_STATE`, `ORCH_RESTART_MARKER`, `ORCH_LOG`, `ORCH_REPORT`, …) — `UHOME` единственное исключение
```

Команды выполнены с `TMPDIR=/tmp/dev-harness-verify` и `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`:
```
$ bash scripts/pre_critic.sh --repo . contracts/090-fix-orch-peak-home-install-safe-dir.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=1
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
pre_critic rc=0
$ bash scripts/check_sdacha.sh . contracts/090-fix-orch-peak-home-install-safe-dir.md --run
СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)
check_sdacha rc=0
$ bash fixtures/fix_090_orch_peak_home/red_install_local_config.sh
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ A: предусловия выполнены → отказ только на chattr
снимок предыдущей версии: /tmp/dev-harness-verify/090-1795990559-2193772-21383/sbin/.rollback
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ B: hooksPath=/evil/other → отказ с именованным значением
снимок предыдущей версии: /tmp/dev-harness-verify/090-1795990559-2193772-21383/sbin/.rollback
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ C: ключа нет → честный fail-closed
снимок предыдущей версии: /tmp/dev-harness-verify/090-1795990559-2193772-21383/sbin/.rollback
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ D: autoSetupMerge=true → отказ с прочитанным значением
ЗЕЛЁНО(090-install): предусловия 081 читаются из файла (не через --local), ложный отказ Н-216 ушёл, fail-closed жив
install rc=0
```

## Не проверено

Production-миграция, полный агрегатор 090 и атаки/стабы 234 не запускались: это последующая реализация 234, а не данная документальная дельта. Неизменённый frozen 090 повторно по существу не судился. Фактическая модель и независимость ожидают сверки оркестратором; слово владельца по авторству отдельно не проверялось. Предыдущий FAIL доступен в `/tmp/dev-harness-verify/s2-crit090-v2-fail.md`, не в истории кандидата, поэтому карта выше содержит прямые статусы без исторических ссылок.
