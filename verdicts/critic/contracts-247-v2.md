accept
OBJECT=6360acb9cdb86d9626164902f181f673fdd295e8
СУД: repo=dev-harness; предмет=247; фаза=контракт v2; роль=critic; вызов=1 (узкий, v2); сессия=Crit247v2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=6360acb9cdb86d9626164902f181f673fdd295e8; предыдущий=нет

## Область и результат

Узкий суд по R-0925: только изменение текста v2. V1 принят в `verdicts/critic/contracts-247-v1.md`; реализация не судится повторно. `git log --format='%h %an|%cn%n%B' 48c40b1f3..6360acb9c` rc 0: один коммит 6360acb9c, автор и коммиттер architect, не critic; тело содержит ровно один раз без отступа предъявленную в задании строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ. `git show --stat 6360acb9c`, `git diff 48c40b1f3 6360acb9c` и `git diff --numstat 48c40b1f3 6360acb9c` rc 0: единственный файл `contracts/247-done-nechislovye-metki-vyzova.md`, три добавленные строки — проба потребителя, census и пустая строка. Предмет, критерии, риск, зоны и ПРОВОДКА не изменены. Формат сопоставлен с `contracts/016-izoljacija-agenta.md:299,344` и `contracts/248-done-perenos-obekta-sudej.md:59-60`. Пара `scripts/done_contract.sh<TAB>scripts/check_spec_ready.sh` прочитана в `scripts/consumers.d/done_contract.sh__check_spec_ready_sh.tsv`.

## Проверки

- `git remote -v` rc 0: origin первоначально отсутствовал; первоначальный `git fetch --no-tags origin main wip/247/critic wip/247/architect-f` rc 128 по этой причине. После `git remote add origin ssh://git@github.com/a3ka/dev-harness.git` та же команда fetch rc 0.
- `git switch -C wip/247/critic 6360acb9cdb86d9626164902f181f673fdd295e8` и `git rev-parse HEAD` rc 0, HEAD равен OBJECT.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 6360acb9cdb86d9626164902f181f673fdd295e8 --subject 247 --role critic` rc 0.
- `bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md` rc 0, `OK`.
- `bash scripts/check_provodka.sh --grammar . contracts/247-done-nechislovye-metki-vyzova.md` rc 0.
- `bash scripts/check_threat_model.sh . contracts/247-done-nechislovye-metki-vyzova.md` rc 0, секция валидна: 5 защищает, 7 не защищает.
- `cat scripts/consumers.d/*.tsv | wc -l` rc 0: `6`.
- Первый `bash scripts/pre_judge.sh verdict --repo "$PWD" --file "$PWD/verdicts/critic/contracts-247-v2.md"` rc 1, `KARTA_NE_SHTATNA`: исправлен статус строк карты.

Модельный след `bash scripts/models_actual.sh --tsv --bind --session Crit247v2` rc 0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit247v2	6360acb9cdb86d9626164902f181f673fdd295e8
critic	openai-codex/gpt-6.1-terra	allowed	Crit247v2	6360acb9cdb86d9626164902f181f673fdd295e8
```
Назначение `critic → apex-sol → @gpt-terra` сверено с `config/agent_models.json`.

## Карта классов

К-01: чисто — вход diff и три двери выше; сдаточный лист не изменён.
К-02: чисто — вход R-0925 задания и текст commit message.
К-03: чисто — без изменений с v1, вход diff, замороженные обязательства не менялись.
К-04: чисто — без изменений с v1, вход diff, зоны не менялись.
К-05: чисто — вход diff; новая потребительская команда rc 0.
К-06: чисто — без изменений с v1, вход diff, обработка среды не менялась.
К-07: чисто — новая потребительская команда rc 0.
К-08: чисто — без изменений с v1, вход diff, предметные операции не менялись.
К-09: чисто — без изменений с v1, вход diff, входная грамматика не менялась.
К-10: чисто — без изменений с v1, вход diff, наблюдаемые эффекты не менялись.
К-11: чисто — без изменений с v1, вход diff, оракул не менялся.
К-12: чисто — без изменений с v1, вход diff, формат и валидатор не менялись.
К-13: н/п — дельта не вводит секреты.
К-14: чисто — без изменений с v1, вход diff, запреты не добавлены.
К-15: чисто — census consumers, команда и rc выше.
К-16: чисто — без изменений с v1, вход diff, риск и модель угроз не менялись.
К-17: н/п — продуктовая модель 188 не объявлена, дельта её не вводит.

## Непроверенное и дальнейшие двери

Не запускались тяжёлые батареи, `check_sdacha.sh --run`, предыдущие мутации и живой `done_contract.sh`: по заданию это вне узкой проверки текста; реализация, CI и фактический done проекта не проверялись. Оркестратору до материализации сверить независимость и дополнить HANDOFF фактическими сессией и моделью. До freeze проверить штатные требования и переход 224/231, названные в контракте и прежнем вердикте. СОВЕТ contracts/247-done-nechislovye-metki-vyzova.md:103 — после freeze v2 для done потребуются вердикты adversary и reviewer на v2; их вызовы предусмотрены R-0925.
