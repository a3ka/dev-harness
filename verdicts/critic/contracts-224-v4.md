accept
OBJECT=583312f135f6613a3fd884c73cfc86085730a0af
СУД: repo=dev-harness; предмет=224; фаза=контракт v4; роль=critic; вызов=1 (узкий, v4); сессия=Crit224w; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=583312f135f6613a3fd884c73cfc86085730a0af; предыдущий=нет

## Граница суда
Узкая адресная замена 224/3 по R-0934/R-0943 и уточнённая дельта листа сдачи; контракт 255 отдельно не судился. Автор обоих коммитов architect; критик не автор. И4 ограничивает числовой конфликт записью kind=numeric-conflict по И1–И4 255, в том числе полным blob и буквальными carrier/role и call номера explicit/legacy; совпадающие числа идут без реестра. Сохранены нечисловое исключение 247, остальные проверки и отказы. Сравнение с 255 уточняет lowercase 40-hex исходного HEAD, полный относительный путь, запрет map, источник опубликованного реестра и остальные предикаты; отсылка к И1–И4 включает их. Прямых оставшихся утверждений о запрете всякого числового исключения не найдено.

СОВЕТ contracts/224-svezhest-verdikta-done.md:50 — после freeze v4 224 дверь done 255 потребует v4 последним frozen; отдельный суд и freeze 255 остаются за его процессом.

## Проверено
- `git remote -v && git fetch --no-tags origin main wip/224/architect-k wip/224/critic wip/255/architect-a && git switch -C wip/224/critic 583312f135f6613a3fd884c73cfc86085730a0af && git rev-parse HEAD`: первая попытка rc 128, origin отсутствовал. `git remote add origin ssh://git@github.com/a3ka/dev-harness.git` и повтор fetch/switch/rev-parse — rc 0, HEAD=OBJECT.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 583312f135f6613a3fd884c73cfc86085730a0af --subject 224 --role critic` — rc 0.
- `git log --format='%H %an|%cn%n%B' origin/main..583312f135f6613a3fd884c73cfc86085730a0af` — rc 0, два architect-коммита 90db940e9 и 583312f13; разрешительная строка первого коммита называет только contracts/224-svezhest-verdikta-done.md и v4.
- `git diff frozen/contracts/224/3^{commit} 583312f135f6613a3fd884c73cfc86085730a0af -- contracts/224-svezhest-verdikta-done.md` — rc 0, только версия, И4 и связанные формулировки приёмки/модели угроз. `git show origin/wip/255/architect-a:contracts/255-done-chislovaja-metka-protivorechit-imeni.md` — rc 0, сверены И1–И4. Поиск «числов|реестр|исключени» в 224 выполнен.
- `git diff --stat 90db940e9 583312f135f6613a3fd884c73cfc86085730a0af` — rc 0, только SDACHA.md и SDACHA-EVIDENCE.md; содержательный diff не меняет клетки/стабы, фиксирует зелёные двери после done 247 и явно отделяет исторический rc от измеренного. Полный --run автором заявлен rc 0; мной не воспроизводился.
- `git diff --stat 7498c3e5a 583312f135f6613a3fd884c73cfc86085730a0af` — rc 0, контракт и два указанных файла листа. Текущий `origin/main` продвинулся до 819470a8d9567455e1b89d6c7f1930eb5dfa1835; прямой diff с ним содержит 46 файлов, поскольку общий предок — 7498c3e5a, и не является авторской дельтой объекта.
- `bash scripts/check_spec_ready.sh . contracts/224-svezhest-verdikta-done.md` — rc 0, OK.
- `bash scripts/check_provodka.sh --grammar . contracts/224-svezhest-verdikta-done.md` — rc 0.
- `bash scripts/check_threat_model.sh . contracts/224-svezhest-verdikta-done.md` — rc 0, 3/3 буллета.
- `python3 -B fixtures/workshop_project/done_metki_247/context.py --snapshot` — rc 0, SNAPSHOT_OWNERS 135 BLOBS 135 OVERLAPS 328 DECLARED 328 MISSING 0 EXTRA 0. Без --snapshot — rc 1, FROZEN 231 BLOBS 230 OVERLAPS 351 DECLARED 328 MISSING 23 EXTRA 0. `git diff --exit-code origin/main 583312f135f6613a3fd884c73cfc86085730a0af -- fixtures/workshop_project/done_metki_247/context.py contracts/247-done-nechislovye-metki-vyzova.md` — rc 0; blob-идентификаторы обоих входов на main и OBJECT равны. Теги в этой копии одни и те же; отказ census не вызван дельтой 224. Непосредственный запуск на checkout main не выполнялся.
- `pre_judge.sh verdict` дважды rc 1: отсутствовала карта, затем её статусы не соответствовали машинной грамматике; исправлено ниже.

## Карта классов
К-01: чисто — check_spec_ready rc 0, check_provodka --grammar rc 0, check_threat_model rc 0; сдаточный лист сверенный diff.
К-02: чисто — входы R-0934 в задании и И1–И4 255, git show rc 0.
К-03: чисто — diff frozen/contracts/224/3 rc 0, адресная замена.
К-04: чисто — diff 7498c3e5a rc 0, зоны не менялись.
К-05: чисто — входы строки 63–69 224, команды неизменны кроме оговорки И4.
К-06: н/п — узкая дельта не меняет обработку среды.
К-07: н/п — новых дверей нет, достижимость нового 255 судят отдельно.
К-08: н/п — дельта не меняет клетки; адресная реализация 255 судится отдельно.
К-09: н/п — расширение проверок предмет 255.
К-10: н/п — наблюдения rc, труб и тега не менялись.
К-11: н/п — свидетель не менялся.
К-12: н/п — оракул не менялся.
К-13: н/п — дельта не касается секретов.
К-14: чисто — вход 224 И4: совпадающие числовые метки без реестра.
К-15: чисто — diff --stat 90db940e9 rc 0, два сдаточных файла.
К-16: чисто — check_threat_model rc 0, граница конфликта привязана к 255 И1–И4.
К-17: н/п — станционный ремонт, продуктовая модель не объявлена.

## Модельный след
`bash scripts/models_actual.sh --tsv --bind --session Crit224w` — rc 0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit224w	583312f135f6613a3fd884c73cfc86085730a0af
critic	openai-codex/gpt-6.1-terra	allowed	Crit224w	583312f135f6613a3fd884c73cfc86085730a0af
```
config/agent_models.json: critic → apex-sol → @gpt-terra; фактическая модель совпадает.

## Не проверено и до freeze
Тяжёлые --run/--model/--stabs и production не запускались: суд только адресной doc-дельты, автор представил свидетельство сдачи. Атаки батареи 255 и его freeze — отдельный предмет. Для freeze необходимы доставка этого коммита вердикта на ветку предмета и штатная заморозка orchestrator; этот вердикт не создаёт frozen-тег.
