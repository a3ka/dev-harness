accept
OBJECT=afff16d9b5d85cbbd8f50c21df4169134f1991f4
СУД: repo=dev-harness; предмет=090; фаза=v2; роль=critic; вызов=3 (узкий по m3056, путь А); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit090v2c; SHA=afff16d9b5d85cbbd8f50c21df4169134f1991f4; предыдущий=accept вызова 2, OBJECT 95abc89ab4564c4c255c5dda91fcb38b1acbbc5c; исключение=узкий вызов по m3056

## Область и результат

Узкий суд нового OBJECT: относительно дерева принятого вызова 2 добавлены только строка живой пробы потребителя `contracts/090-fix-orch-peak-home-install-safe-dir.md:253` и census-строка в конце файла, плюс пустые разделительные строки. Прежний accept и неизменённый frozen по существу не пересуждались. `git diff de168f018 HEAD` показывает только этот файл и эти добавления. Diff от `frozen/contracts/090/1` подтверждает прежние КОНТЕКСТ, СДАЧА, ПРЕДПОСЫЛКИ и замены имени ORCH_MARK на ORCH_RESTART_MARKER с пояснением миграции, а также две новые строки; иных изменений текста контракта нет. Тег получен с origin и разрешается в 6a4bb8cacdaed7d4c4ec50141928d96c765708fe.

`cat scripts/consumers.d/*.tsv | wc -l` вернул 6 (rc 0). `bash scripts/check_consumers.sh . contracts/090-fix-orch-peak-home-install-safe-dir.md` и затем `bash scripts/check_spec_ready.sh . contracts/090-fix-orch-peak-home-install-safe-dir.md` прошли совместной цепочкой rc 0; единственный вывод — `OK`. Реальное выполнение второй команды в цепочке доказывает rc 0 первой.

## Карта классов

К-01: чисто — вход: две добавленные строки; check_consumers, check_spec_ready, pre_critic и check_sdacha --run rc 0.
К-02: без изменений с вызова 2
К-03: без изменений с вызова 2
К-04: без изменений с вызова 2
К-05: чисто — вход: проба check_spec_ready выполнена, rc 0.
К-06: без изменений с вызова 2
К-07: чисто — вход: реальные check_consumers и check_spec_ready на OBJECT rc 0.
К-08: без изменений с вызова 2
К-09: без изменений с вызова 2
К-10: без изменений с вызова 2
К-11: без изменений с вызова 2
К-12: чисто — вход: реальный check_spec_ready проверяет census и существующие зоны, rc 0.
К-13: без изменений с вызова 2
К-14: без изменений с вызова 2
К-15: чисто — `cat scripts/consumers.d/*.tsv | wc -l` rc 0, вывод 6; check_spec_ready rc 0.
К-16: без изменений с вызова 2
К-17: без изменений с вызова 2

## Сырые результаты дополнительных дверей

Команды выполнены последовательно через `&&` с TMPDIR=/tmp/dev-harness-verify и VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; вся цепочка rc 0, значит каждая команда rc 0:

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
$ bash scripts/check_sdacha.sh . contracts/090-fix-orch-peak-home-install-safe-dir.md --run
СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)
$ bash fixtures/fix_090_orch_peak_home/red_install_local_config.sh
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ A: предусловия выполнены → отказ только на chattr
снимок предыдущей версии: /tmp/dev-harness-verify/090-1795993778-1112021-1422/sbin/.rollback
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ B: hooksPath=/evil/other → отказ с именованным значением
снимок предыдущей версии: /tmp/dev-harness-verify/090-1795993778-1112021-1422/sbin/.rollback
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ C: ключа нет → честный fail-closed
снимок предыдущей версии: /tmp/dev-harness-verify/090-1795993778-1112021-1422/sbin/.rollback
установлено: root-часть (orch-peak + 8 юнитов)
  ✓ D: autoSetupMerge=true → отказ с прочитанным значением
ЗЕЛЁНО(090-install): предусловия 081 читаются из файла (не через --local), ложный отказ Н-216 ушёл, fail-closed жив
```

## Граница

Модель-факт и независимость подлежат сверке оркестратором по трейсу до материализации вердикта. Миграция, полный агрегатор 090 и атаки 234 относятся к последующей реализации, не к этой документальной дельте.
