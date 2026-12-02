# Четыре двери перед critic — 235/v2 (Б)

pwd: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t0b50e19cf/m`

Контракт: 925fcd1d3; лист: соседний `../SDACHA.md`. Двери запускались по одной, отдельными вызовами, после завершения предыдущей. Между вызовами нет параллельной проверки.

Каждая команда имела одинаковый env-префикс:

```text
env TMPDIR=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t0b50e19cf/m/.n235-scratch/tmp VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=3600
```

## 1. pre_critic

`bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md` → rc 0; 2159.76 с. Полный сырой вывод:

```text
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=4
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
```

## 2. precision

`bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md` → rc 0; 16.26 с. Полный сырой вывод:

```text
OK
```

## 3. provodka grammar

`bash scripts/check_provodka.sh --grammar . contracts/235-zakryt-spawn.md` → rc 0. stdout/stderr пусты.

## 4. sdacha

`bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run` → rc 0; 2102.15 с. Полный сырой вывод:

```text
СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=2)
```

## Граница результата

Это двери текста/листа с текущими красными ожиданиями ДО production (Б), не приёмка реализации. Собственный последовательный замер ДО/ПОСЛЕ готового прототипа хранится в `logs/results.json` и полных stdout/stderr. Production, клетки, registry, CI, frozen и общий журнал не изменялись. Push, установка и live-сессии не выполнялись. Блокеров нет.
