accept
OBJECT=e9b87400c3512946bf5fa842ef4d291adc78e3da
СУД: repo=dev-harness; предмет=085; фаза=v3; роль=critic; вызов=2/2 (узкий по m3056); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit085v3b; SHA=e9b87400c3512946bf5fa842ef4d291adc78e3da; предыдущий=accept вызова 1; исключение=нет. Модель-факт и независимость сверяет оркестратор до материализации.

Предмет — только две строки после прежнего accept: `git diff f2a35ff65 HEAD` rc 0 показывает лишь объявление потребителя и замер census в contracts/085-cikl-perezapuska-repo.md:414,444. Тело «нет» в разделе требований сохранено. Старый accept по существу не пересудим.

## Карта классов

К-01: чисто — pre_critic, check_consumers.sh, check_spec_ready.sh, check_ceilings.sh и check_sdacha.sh --run rc 0.
К-02: без изменений с вызова 1
К-03: без изменений с вызова 1
К-04: без изменений с вызова 1
К-05: без изменений с вызова 1
К-06: без изменений с вызова 1
К-07: чисто — реальный check_consumers.sh и check_spec_ready.sh rc 0 на OBJECT.
К-08: без изменений с вызова 1
К-09: без изменений с вызова 1
К-10: без изменений с вызова 1
К-11: без изменений с вызова 1
К-12: без изменений с вызова 1
К-13: без изменений с вызова 1
К-14: без изменений с вызова 1
К-15: чисто — `cat scripts/consumers.d/*.tsv | wc -l` rc 0, вывод 6; check_sdacha.sh --run rc 0, двери=8 карта=17/17 дельта=2.
К-16: без изменений с вызова 1
К-17: без изменений с вызова 1

## Прогоны

- `bash scripts/check_consumers.sh . contracts/085-cikl-perezapuska-repo.md`: rc 0, вывода нет.
- `bash scripts/check_spec_ready.sh . contracts/085-cikl-perezapuska-repo.md`: rc 0, `OK`.
- `bash scripts/check_ceilings.sh .`: rc 0, `потолки в порядке`.
- `bash scripts/pre_critic.sh --repo . contracts/085-cikl-perezapuska-repo.md`: rc 0, `КРИТИК: дверь зелёная`. Первый прогон прерван таймаутом 120 с; повтор с таймаутом 600 с завершился за 198,89 с.
- `bash scripts/check_sdacha.sh . contracts/085-cikl-perezapuska-repo.md --run`: rc 0, `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)`.
- `bash fixtures/ops_server/red_cikl_perezapuska_085.sh fast`: rc 0, `итог 085 fast: красных=0`; клетки р0, л1, п1, м1 зелёные.
