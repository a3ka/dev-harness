accept
OBJECT=9e333016c6648d350b882b07ecc3f4932fb48ad1

СУД: repo=dev-harness; предмет=083; фаза=v4 (новая версия по R-0425, m3462); роль=critic; вызов=1/3 по v4 (предмет открыт до 2026-10-24, прежний порядок); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit083b; модель-факт=openai-codex/gpt-6.1-terra; SHA=9e333016c6648d350b882b07ecc3f4932fb48ad1; предыдущий=critic accept круг 3 дельты zone-expansion v3 (verdicts/critic/contracts-083-v6.md; frozen/contracts/083/3); исключение=нет.

## Область и независимость

Первый суд v4: аддитивный текст v4 и поле ПРЕДПОСЫЛКИ, 24 замены предикатов, лист сдачи и доказательство; frozen v1–3 не пересуждаются. Источник границы — задание с R-0425. `bash scripts/models_actual.sh --tsv --bind` rc 0: `critic openai-codex/gpt-6.1-terra allowed Crit083b 9e333016c6648d350b882b07ecc3f4932fb48ad1`; авторы — другие сессии architect, Sol, разрешены. Трасса не показывает fallback судьи.

## Проверки и свидетельства

- `git diff 'frozen/contracts/083/3^{commit}' HEAD -- contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md` rc 0: только новая зона architect и аддитивный раздел v4. `git diff cb6656ff8^ cb6656ff8 -- fixtures/ci_gen_083/red_ci_a_083.sh` rc 0: 22 замены строк, 24 операции; флаги, аргументы, логические связки и остальной текст сохранены. `--stat`: 22 insertions, 22 deletions.
- `bash scripts/check_sdacha.sh . contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md --run` rc 0: `СДАЧА: лист зелёный (двери=4 карта=17/17 дельта=0)`. Это повтор листа и четырёх его дверей; отдельно результаты дверей не приписываются собственным отдельным запускам. `bash scripts/check_precision_gate.sh <scratch> contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md` rc 0, `OK`.
- В одноразовом SSH-клоне из OBJECT `fixtures/ci_gen_083/proof_v4.py` rc 0. Для каждой из 24 операций отдельно: короткие исходная/here-string/full-drain 0/1, исходная труба на >1 МиБ 141, here-string 0; обе мутации имеют отличающийся rc. Вывод: `PREDICATES=24 CHANGED_LINES=22 SIGPIPE=24 ALWAYS_TRUE_CAUGHT=24 CHANGED_NEEDLE_CAUGHT=24`. Это тест операций, не запуск каждого полного мутированного мира клетки; строки DIFFERENTIAL в скрипте печатаются буквально, а не являются отдельным прогоном check_zones.
- Независимый A/B запуск `bash fixtures/_krasnye_083.sh` в том же клоне с тегами: A=b2f1d380c rc 1, `083-батарея: ok=139 FAIL=3`; B=cb6656ff8 rc 1, `083-батарея: ok=141 FAIL=1`. На A И0/check_zones и И0б/check_zones ошибочны при rc субъекта 0; на B обе зелёные. На обоих осталась клетка И0б/check_charter с `уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в 02bea1aa`; ROADMAP-диагностика только A относится к изменённому окну HEAD~1..HEAD. На обоих `083-Г11-стабы: поймано=8 пропущено=0`. Сырой вывод прогонов: artifact://5431 и artifact://5446. Раннер 083 не имеет отдельного интерфейса `--stabs`: стаб-пак исполняется самим обычным прогоном.

## Собственные атаки

Замена существующей операции поиска на `:` на отсутствующем маркере; команда rc 0:

```sh
bash -uo pipefail -c 'out="no marker"; chk=check_zones; if grep -q "incr: $chk судит .* (0 коммитов)" <<<"$out"; then echo honest=accepted; else echo honest=rejected; fi; if :; then echo mutant=accepted; else echo mutant=rejected; fi'
```

Сырой вывод:
```text
honest=rejected
mutant=accepted
```

Возврат исходного конвейера под отрицанием, вход — маркер k3 в начале вывода больше 1 МиБ; команда rc 0:

```sh
bash -uo pipefail -c 'printf -v filler "%*s" 1048576 ""; log="k3"$'"'"'\n'"'"'"$filler"; if ! printf "%s" "$log" | grep -q k3; then echo original=accepts_absence; else echo original=rejects_absence; fi; if ! grep -q k3 <<<"$log"; then echo repaired=accepts_absence; else echo repaired=rejects_absence; fi'
```

Сырой вывод:
```text
original=accepts_absence
repaired=rejects_absence
```

Обе пробы — операции, а не отдельные полные мутированные клетки. Первая подтверждает различимость на уровне rc, вторая — исправление реального класса SIGPIPE с отрицательной полярностью; доказательство автора дополнительно связывает операции с исходником побайтовым преобразованием.

## Находки и остатки

Блокирующих находок нет.

СОВЕТ contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md:497 — мутации proof_v4.py исполняются на извлечённых операциях, не внутри целого управления каждой клетки; счётчик `CAUGHT` не следует понимать как 24 полноценных красных прогона батареи. Ловец — reviewer при приёмке, если потребуется дополнительное свидетельство интеграции.

Остаток Н-497: красная И0б/check_charter остаётся реальной и не выдаётся за успех; ловец — отдельное лечение main и reviewer. Иные семьи SIGPIPE вне границы R-0425; ловец — отдельные предметы.

## Карта классов

К-01: чисто — `check_sdacha --run` rc 0, precision-gate rc 0.
К-02: чисто — вход: R-0425 и задание, дифференциал A/B.
К-03: чисто — вход: diff от frozen/contracts/083/3 только аддитивен.
К-04: чисто — вход: зоны контракта, precision-gate rc 0.
К-05: чисто — вход: приёмка v4 и команды листа с rc; красный main-хвост назван отдельно.
К-06: чисто — вход: обработка исключений proof_v4.py возвращает INFRASTRUCTURE rc 2.
К-07: чисто — вход: Bash/grep, живой A/B и rc proof; зелёное всей батареи не заявлено.
К-08: чисто — вход: 24 операции, независимая операция-мутант и точное преобразование A/B; ограничение интеграционной мутации названо выше.
К-09: чисто — вход: 24 операции, обе полярности, короткие и большие свидетели proof.
К-10: чисто — вход: реальные Bash/grep rc и stdout батареи, а не печатный маркер субъекта.
К-11: чисто — вход: git-объекты A/B, свидетели proof и независимый прогон A/B.
К-12: чисто — вход: реальный Bash/grep, не новый парсер формата CI.
К-13: н/п — секретные входы и наружные строки секретов в v4 не вводятся.
К-14: чисто — вход: full-drain и here-string согласуются на коротких присутствующих и отсутствующих свидетелях.
К-15: чисто — вход: proof 24/22 и живой счёт A 139/3, B 141/1.
К-16: чисто — вход: обычный класс риска и граница R-0425; Н-497 назван.
К-17: н/п — изменений продуктовой архитектурной модели и новых writers нет.
