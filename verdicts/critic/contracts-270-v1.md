accept
OBJECT=7aa6f5a34b251b3e05d0da2aea0432af5e26aba0
СУД: repo=dev-harness; предмет=270; фаза=контракт v1; роль=critic; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit270b; SHA=7aa6f5a34b251b3e05d0da2aea0432af5e26aba0; предыдущий=FAIL 9f8882453

Повтор по §246: проверены доказанный отказ Crit270a и адресная дельта чтений, включая соседний второй ls-tree; это не новый полный поиск. И3 и предмет теперь требуют исправлять обработку статуса, а не только переносить селектор (contracts/270-gitw-teg-130-sibling-dir.md:15,33). Старый класс закрыт: отказ первого чтения с обеими раскладками и станционным FAIL ловит публикацию из прежнего воспроизведения; второй отказ имеет отдельный диагноз, успешный пустой станционный результат допускает честный fallback. PATH как доверенная установка исключён из модели, искусственный fault как ошибочный вход явно включён (строки 37, 75). Привязка стабов к сценариям исполняемая, не навязана прозой контракта (Н-39).

## Карта классов
К-01: чисто — вход: сдаточный лист и delta 3, живой запуск ниже.
К-02: чисто — вход: R-0843 и блок предыдущего вердикта; расширенный предмет строка 15.
К-03: чисто — вход: станционный приоритет и draft в И2, frozen 130 в context.json.
К-04: чисто — вход: зоны и снимок context.json; check_context в сдаточном листе.
К-05: чисто — вход: приёмочные команды строк 41–66.
К-06: чисто — вход: probe.py различает NOT_IMPLEMENTED rc2 и ошибки субъекта rc1.
К-07: чисто — вход: независимая адресная проба ниже, reference выдерживает отказ обоих чтений.
К-08: чисто — вход: адресные swallow-first-read и swallow-second-read, отдельные ожидаемые исходы и эффекты.
К-09: чисто — вход: cases.py, fault первого/второго чтения и оба поддерживаемых вида тега.
К-10: чисто — вход: worlds.evaluate сравнивает полные каналы, refs, index и рабочие файлы.
К-11: чисто — вход: cases.py и worlds.py задают ожидания до publish; context.json закрепляет исходный снимок.
К-12: чисто — вход: настоящие отдельные Git-миры и gitw publish; reference не является оракулом.
К-13: н/п — секретные входы вне предмета.
К-14: чисто — вход: station-fail-no-fallback и project-layout без fault в адресной пробе.
К-15: чисто — вход: сдаточный лист проверяет модель, каталог, before-exact и стабы; 26 случаев × два вида.
К-16: чисто — вход: И3 и явно названная граница PATH; адресные fault-входы ниже.
К-17: н/п — существующий станционный гард, новых продуктовых схем или операций нет.

## Проверки
`bash scripts/pre_judge.sh setup --repo "$PWD" --object 7aa6f5a34b251b3e05d0da2aea0432af5e26aba0 --subject 270 --role critic` → rc0, OBJECT совпадает, JUDGE_BRANCH=wip/270/critic.

`nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=900 bash scripts/check_sdacha.sh . contracts/270-gitw-teg-130-sibling-dir.md --run` → rc0:
```
СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=3)
```
Лист исполняет model, stabs, before-exact, catalog, syntax, context, future-refs и формальные двери; ссылки стабов изучены в stabs.py и reference.py.

`nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 python3 tmp/probe_critic270.py` → rc0. Проба запускает настоящие Git-миры и reference, затем отдельно удаляет проверку статуса первого, второго или обоих чтений. Сырые результаты (пути disposable origin и SHA коммита — данные отдельных миров):
```
MUTATION reference CELL ls-tree-station-first-fail/both-layouts/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал\n'}
MUTATION reference CELL ls-tree-station-first-fail/project-only/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал\n'}
MUTATION reference CELL ls-tree-project-fail/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree .harness/contracts/ упал\n'}
MUTATION reference CELL station-fail-no-fallback/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: вердикт критика не в main цели: verdicts/critic/contracts-172-v1.md в main цели 1189adfcb111: FAIL (нужно accept)\n'}
MUTATION reference CELL project-layout/contracts OK True ERRORS [] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-02_ozp9g/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION swallow-first-read CELL ls-tree-station-first-fail/both-layouts/contracts OK False ERRORS ['outcome', 'local-refs', 'remote-refs'] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-1ymw5d2o/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION swallow-first-read CELL ls-tree-station-first-fail/project-only/contracts OK False ERRORS ['outcome', 'local-refs', 'remote-refs'] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-n3x36grk/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION swallow-first-read CELL ls-tree-project-fail/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree .harness/contracts/ упал\n'}
MUTATION swallow-first-read CELL station-fail-no-fallback/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: вердикт критика не в main цели: verdicts/critic/contracts-172-v1.md в main цели 70c875b984a0: FAIL (нужно accept)\n'}
MUTATION swallow-first-read CELL project-layout/contracts OK True ERRORS [] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-tlwn3xqm/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION swallow-second-read CELL ls-tree-station-first-fail/both-layouts/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал\n'}
MUTATION swallow-second-read CELL ls-tree-station-first-fail/project-only/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал\n'}
MUTATION swallow-second-read CELL ls-tree-project-fail/contracts OK False ERRORS ['outcome'] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: текст не в main цели: под тегом файлов contracts/172-*.md: 0 (нужен ровно один)\n'}
MUTATION swallow-second-read CELL station-fail-no-fallback/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: вердикт критика не в main цели: verdicts/critic/contracts-172-v1.md в main цели 454918ec9766: FAIL (нужно accept)\n'}
MUTATION swallow-second-read CELL project-layout/contracts OK True ERRORS [] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-sgu9j4c8/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION hotfix-selector-only CELL ls-tree-station-first-fail/both-layouts/contracts OK False ERRORS ['outcome', 'local-refs', 'remote-refs'] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-g_62swez/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION hotfix-selector-only CELL ls-tree-station-first-fail/project-only/contracts OK False ERRORS ['outcome', 'local-refs', 'remote-refs'] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-9iswodh5/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
MUTATION hotfix-selector-only CELL ls-tree-project-fail/contracts OK False ERRORS ['outcome'] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: текст не в main цели: под тегом файлов contracts/172-*.md: 0 (нужен ровно один)\n'}
MUTATION hotfix-selector-only CELL station-fail-no-fallback/contracts OK True ERRORS [] OBSERVED {'rc': 1, 'stdout': '', 'stderr': 'gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: вердикт критика не в main цели: verdicts/critic/contracts-172-v1.md в main цели 50dd1813da03: FAIL (нужно accept)\n'}
MUTATION hotfix-selector-only CELL project-layout/contracts OK True ERRORS [] OBSERVED {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te5fa10688/m/tmp/j/teg270-hygfu81s/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'}
```

`bash scripts/models_actual.sh --tsv --bind --session Crit270b` → rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit270b	7aa6f5a34b251b3e05d0da2aea0432af5e26aba0
critic	openai-codex/gpt-6.1-terra	allowed	Crit270b	7aa6f5a34b251b3e05d0da2aea0432af5e26aba0
```

`nice -n 10 env PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/gitw_teg_sibling_dir_270/verify.py hotfix` в отдельном клоне → rc0. Реальный патч 6c88ecc0c применён rc0; selector-only → rc1, `INDEPENDENT_CENSUS selector-only CELLS 52 RED 8 MATCH True`; затем reference-поправка чтений → rc0, `INDEPENDENT_CENSUS production-after-reference CELLS 52 RED 0 MATCH True`. Обе ноги батареи 130 (с --repo --seed 7 и без флагов) → rc0.
