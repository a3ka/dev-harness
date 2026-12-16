accept
OBJECT=5bb3cf7465fca548034c07a16db51feee2a7599d
СУД: repo=dev-harness; предмет=258; фаза=контракт v2; роль=critic; вызов=1 (узкий, v+1: только добавление ПОТРЕБИТЕЛЬ+census по двери 116); сессия=Crit258v2b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=5bb3cf7465fca548034c07a16db51feee2a7599d; предыдущий=accept Crit258c (v1, wip/258/critic-v1)

## Решение и область

Две добавленные строки contracts/258-fast-track.md:122-123 соответствуют образцу 248 и проверены на реально исполняемой двери; прочее тело 258 не менялось. Нарушений в дельте не найдено. Предыдущий accept прочитан из `wip/258/critic-v1`, автор дельты architect, судья critic. Нового полного суда не было.

## Карта классов

К-01: чисто — check_provodka и ceilings rc 0
К-02: н/п — вне узкой дельты; принято Crit258c v1
К-03: н/п — вне узкой дельты; принято Crit258c v1
К-04: чисто — diff контракта от v1, зоны неизменны
К-05: чисто — check_spec_ready rc 0
К-06: н/п — вне узкой дельты; принято Crit258c v1
К-07: чисто — check_consumers rc 0 и две мутации rc 1
К-08: н/п — вне узкой дельты; принято Crit258c v1
К-09: н/п — вне узкой дельты; принято Crit258c v1
К-10: чисто — исполняемая проба check_spec_ready rc 0
К-11: н/п — вне узкой дельты; принято Crit258c v1
К-12: н/п — вне узкой дельты; принято Crit258c v1
К-13: н/п — вне узкой дельты; принято Crit258c v1
К-14: н/п — вне узкой дельты; принято Crit258c v1
К-15: чисто — wc -l rc 0 вывод 6
К-16: н/п — вне узкой дельты; принято Crit258c v1
К-17: н/п — вне узкой дельты; принято Crit258c v1

## Проверки

- `git rev-parse HEAD`: 5bb3cf7465fca548034c07a16db51feee2a7599d; `bash scripts/pre_judge.sh setup --repo "$PWD" --object 5bb3cf7465fca548034c07a16db51feee2a7599d --subject 258 --role critic` rc 0.
- `git diff 'frozen/contracts/258/1^{commit}' 5bb3cf7465fca548034c07a16db51feee2a7599d -- contracts/258-fast-track.md` rc 0: ровно две указанные строки добавлены, удалений нет. `git diff ae3d1ea5a7e08a6e24d79e14571a308cee6a551e 5bb3cf7465fca548034c07a16db51feee2a7599d --stat` rc 0: один файл, 2 вставки. При этом заявленное заданием ожидание, что *общий* `git diff --stat` от тега до OBJECT покажет один файл, неверно: фактически 58 файлов, +9930 −661; это включает ранее приземлённую реализацию и другую историю между v1 и базой ae3d1ea5, а не дельту v2. Текст самого контракта от v1 отличается только двумя строками, а весь коммит v2 — только этим файлом.
- Локальный тег изначально был lightweight и fetch без force отказал бы перезаписать его; `git ls-remote` подтвердил тот же peeled commit 651d737077f3d3998419eca06fb36b0f1837fbb3; `git fetch --force origin refs/tags/frozen/contracts/258/1:refs/tags/frozen/contracts/258/1` rc 0 восстановил настоящий annotated tag. Это изменение только локального ref.
- `bash scripts/check_spec_ready.sh . contracts/258-fast-track.md` rc 0, вывод `OK`. Форма строки соответствует `contracts/248-done-perenos-obekta-sudej.md:59` и разбору `scripts/check_consumers.sh:406`; census соответствует regex `scripts/check_consumers.sh:451`. `cat scripts/consumers.d/*.tsv | wc -l` rc 0, вывод `6`.
- `bash scripts/check_consumers.sh . contracts/258-fast-track.md` rc 0, пустой вывод, в том числе предупреждение об окне не появилось.
- Поочерёдно в рабочей копии удалена строка пробы и строка census, после каждой проверки контракт восстановлен `git checkout -- contracts/258-fast-track.md`. С системным TMPDIR и PYTHONDONTWRITEBYTECODE=1:

```text
original rc=0
потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_spec_ready.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы
without probe rc=1
потребители 116: замер маппинга отсутствует (контракт правит писателя scripts/done_contract.sh)
without census rc=1
```

- `bash scripts/check_provodka.sh --grammar . contracts/258-fast-track.md` rc 0; `bash scripts/check_ceilings.sh .` rc 0.
- `bash scripts/check_contract_frozen.sh` rc 1. Сырой предметный вывод:

```text
  FAIL contracts/258-fast-track.md изменён без новой заморозки: на HEAD блоб ffbedf72c13347b217543ba188a1366cb4fe2940, в заморозке v1 — 1f89fd7d8e06ea0e57994c3a536413537a46bd3f. Выход: новый вердикт критика v2, freeze_contract.sh и строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ: в изменяющем коммите
```

До вердикта и заморозки v2 этот отказ предмета ожидаем. Кроме него вывод содержал множество FAIL для других локальных lightweight-тегов и ok других предметов; полный вывод прогона: `artifact://11279`. Прогон предшествовал восстановлению annotated-тега 258; остальные теги не менялись.
- `bash scripts/check_charter.sh --incr "$PWD/tmp/j/charter-base" .`, с предварительно записанным SHA ae3d1ea5a7e08a6e24d79e14571a308cee6a551e в cache, rc 0: `incr: check_charter судит ae3d1ea5..5bb3cf74 (1 коммит)` и `ok   уставной документ изменён с разрешения владельца: contracts/258-fast-track.md в 5bb3cf74`. `git show -s --format=full 5bb3cf7465fca548034c07a16db51feee2a7599d` rc 0: строка владельца присутствует в теле изменяющего коммита, дословность с первоисточником не оценивалась. Ошибочная первоначальная форма с двумя SHA как позиционными аргументами дала rc 1 (первый SHA принят за каталог); корректная форма приведена выше.

ОСТАТОК: полнота protectedPaths и скрытая рисковая семантика вне списка; К-16; продуктовый reviewer.
ОСТАТОК: качество, утверждения и реальный сценарий внутри исполняемого теста; К-10; независимый reviewer.
ОСТАТОК: CommonMark Б1-К/Б3, принятый R-1039; К-10; reviewer.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit258v2b` rc 0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit258v2b	5bb3cf7465fca548034c07a16db51feee2a7599d
critic	openai-codex/gpt-6.1-terra	allowed	Crit258v2b	5bb3cf7465fca548034c07a16db51feee2a7599d
```

## NOT_RUN

`check_sdacha.sh --run` не запускался: оркестратор сообщил pre_critic rc 0, «сдаточный лист красен», «КРИТИК: дверь зелёная» с SDACHA_TIMEOUT_SEK=1800 и SDACHA_BUDZHET_SEK=3500; это свидетельство оркестратора, самостоятельно не перепроверенное. Реализация и прежние остатки v1 не пересуживались; новые полные атаки и батарея не запускались.
