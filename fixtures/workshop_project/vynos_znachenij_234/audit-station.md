# Аудит вшитых значений — станция dev-harness (29.11, ~11:45–11:52 UTC)

Объект: dev-harness main@349d358c8f139acdf8c6013cd385b6e8d3143eb8. Станция не продукт и в архитектуре CompliorOS не описана; норма — её собственные единые источники: config/agent_models.json (AGENTS.md §Модели ролей: версия вне `models` запрещена), /etc/dev-harness/ops.env, harness.project.json (workflowPaths), ops/server/README.md.
Метод: статическое чтение `git archive main` (audit-src/dev-harness); исполнитель — scout AuditStation3. Живые конфиги станции не читались.

| область/модуль | ветка@sha | источник данных/значений | вшитые данные и значения (счёт, примеры путь:строка) | сверка с нормой | вердикт |
|---|---|---|---|---|---|
| Модели: основной механизм | main@349d358c | Проверено: agent_models.json → gen-harness → производные; fallback-route читает реестр | Проверено: генератор разворачивает семейства, версий не задаёт: scripts/gen-harness.ts:238–242,299–328; .omp/extensions/fallback-route.ts:45,97–100 | Проверено: совпало с AGENTS.md:45–52 | ✔ |
| Модель экранного процесса | main@349d358c | Проверено: вместо реестра — константа EK_MODEL | Проверено: 1 полный селектор `openai-codex/gpt-6.1-sol` в .omp/extensions/spawn-guard.ts:238,299–302 (в реестре отдельно config/agent_models.json:14) | Проверено: НЕ совпало с запретом версии вне models; реестр здесь не читается | ✖ |
| Имена провайдеров | main@349d358c | Проверено: реестр + логика интеграций | Проверено: исключения metering `anthropic`, `openai-codex` — scripts/overlay.sh:175–178; ключи ZAI/MINIMAX — scripts/connect_project.sh:188 | Проверено: имена API-переменных — интерфейс; список исключений — политика в коде | частично |
| Репозитории/организации | main@349d358c | Проверено: canonicalRemote профиля используется не везде | Проверено: `a3ka/CompliorOS-architecture` default — scripts/check_architecture_pin.sh:45, scripts/merge_architecture_pr.sh:69; fallback канона — scripts/gitw:194; 2 адреса PR — ops/server/user/orch-tablo:137; 3 адреса Complior-mob — spawn-guard.ts:233–235 | Проверено: gitw сначала читает профиль; ARCH_REPO допускает ENV; табло и экранный гард сравнивают литералы | частично |
| Машинные пути и журналы | main@349d358c | Проверено: /etc/dev-harness/ops.env для peak; отдельный пользовательский ops.env для loop | Проверено: безусловный путь `/home/harness/...--home-harness-dev-harness--` — orch-tablo:59; суффикс сессии mob — :121–124; дубли default — scripts/lib_session.sh:18, ops/server/root/orch-peak:60 | Проверено: peak читает конфиг; табло — нет, привязано к машине | частично |
| Системные каталоги | main@349d358c | Проверено: OPS_SERVER_*/ORCH_* и drop-in | Проверено: /var/lib/orch-agent, /var/lib/ci-artifacts, /var/lib/ci-runner — ops/server/install.sh:174,189,210; drop-in root/gh-runner-complior*-tmpdir.conf:2, gh-runner-complior-ci-artifacts.conf:2 | Проверено: операционные настройки с override | частично |
| Хосты/IP/порты | main@349d358c | Проверено: config/metering.json для прокси | Проверено: прокси читает порт из config/metering.json:3,8 (8765, 127.0.0.1:9999) — scripts/proxy/metering_proxy.ts:297–298,369,633–634; GitHub API литералом — scripts/check_ci_gate.sh:114,197; GITHUB_API_URL поддержан лишь частично (scripts/ci_klass.sh:159,164); IP станции — только в README:469 | Проверено: порт прокси совпало; 80/443 — протокол | частично |
| Лимиты групп и проекты в общих скриптах | main@349d358c | Проверено: литеральная политика замка | Проверено: 3 лимита по 3 и имена Complior-mob/back — scripts/zamok_predmeta.sh:252–258; группировка по basename remote :1333–1341; выбор caps :1747–1751 | Проверено: изменение требует правки кода | ✖ |
| Таймауты и пороги | main@349d358c | Проверено: смесь ENV, профиля, defaults, литералов | Проверено: orch-peak 9 defaults (GRACE/POLL/CTX_SOFT/CTX_HARD/IDLE/IDLE_MAX/SUB_LIVE/HARD_GRACE/HARD_POLL) :49–55,62–63; orch-loop 5 defaults 20/120/60/3/32G :19–24; wait-guard 8 мин/20000 мс/8 MiB — .omp/extensions/wait-guard.ts:26–28; git timeout 5000 мс — spawn-guard:330–333; check_sdacha.sh:77–99 — ENV > профиль > 300/900 | Проверено: ENV-швы есть не для всех; единого стартового профиля нет | частично |
| tmux | main@349d358c | Проверено: peak ищет панель по PID, ORCH_TMUX_SOCK | Проверено: `orch` — документированное имя (orch-loop:8, README:32,403–405) | Проверено: буквальное имя не требуется | ✔ |
| /tmp: worktree и манифесты | main@349d358c | Проверено: TMPDIR, иначе /tmp | Проверено: рабочие worktree и context TSV — scripts/spawn_agent.sh:211,286,292,343,576,582; scripts/make_task.sh:428,503,1205; scratch path-guard.ts:108–109 | Проверено: это сохраняемое рабочее состояние, а не одноразовые файлы; постоянной базы по умолчанию нет | ✖ для устойчивости |
| /tmp: маркер перезапуска | main@349d358c | Проверено: ENV-швы с одинаковыми литеральными defaults | Проверено: scripts/orch_restart.sh:56–57; дубли ops/server/user/orch-loop:17, ops/server/root/orch-peak:44; разные имена переменных ORCH_RESTART_MARKER vs ORCH_MARK | Проверено: нет единого ключа; потеря следа → «сейчас» (restart:351–354) | ✖ / частично |
| Тест-миры, формат, UI-копирайт | main@349d358c | Проверено | Проверено: stub порт 0 — check_metering.sh:93–103,133; фиктивный URL — check_approval.sh:115; CI-мир run-ops093-ci.sh:39,49–54; selftest прокси :944–1014; строки табло :275–289 | Проверено: не доменные данные | ✔ |

## ДОКАЗАТЕЛЬСТВА
Относительно audit-src/dev-harness. «Проверено» = статическое чтение.

### 1. Где источник внешний — проверено
- AGENTS.md:45–52 — models → семейства; производные генерируются.
- config/agent_models.json:14 содержит GPT-Sol; spawn-guard.ts:299–302 сравнивает `item.model !== EK_MODEL`, реестр не читает; :338–340 — 3 remote-литерала; :236–237,350–356 — закреплённые policy path/blob (проектные данные в общем расширении).
- install.sh:158–161,917–926 — пишет 3 машинных ключа ops.env; orch-peak:30–36 читает только ORCH_USER/ORCH_REPO/ORCH_SESS_GLOB. Живое содержимое /etc/dev-harness/ops.env — не проверено.
- orch-loop:12–15 + install.sh:750–753 — отдельный пользовательский ops.env.
- profile_resolver.sh:6–11,131–135,175–179,329–330 — workflowPaths; check_merge_gate.sh:50–52 использует verdicts.
- orch-tablo:183–189 читает registry проекта, но :59,121–124,137,169,230–243 — собственная зашитая раскладка; :83–84,246 выбор потоков по `txt.count('Complior-mob')`/`Complior-back` — проектная логика.

### 2. /tmp — проверено / не проверено
- Проверено: spawn_agent.sh:211,284–292,576–582 — state и worktree под TMPDIR (по умолчанию /tmp); make_task.sh:428,501–503,1205 — манифесты туда же.
- Проверено: нет манифеста → попытка старого $ROOT/.omp/context/<N>.tsv → отказ «нет манифеста make_task» (spawn_agent.sh:343–354).
- Проверено: ветка с тем же именем запрещает новый spawn (spawn_agent.sh:562–566) — потеря worktree не пересоздаётся тем же вызовом (сегодня моб пересоздавал вручную `git worktree add --force`).
- Проверено: peak state уже в /var/lib/orch-peak, lock loop — $HOME/.local/state/dev-harness (orch-peak:45, orch-loop:65–67) — не всё временно.
- Не проверено: какие именно указатели исчезли в 03:32, tmpfiles policy.

### 3. Не нарушения — проверено
- `odelixhq` — комментарий о снятии ODELIX_GITHUB_TOKEN (orch-loop:31–38).
- /root/*, consultant-*, порты 8770/8771 — README:708–717, ручные механизмы вне установки (их тела не проверены).
- 40-hex SHA, mode 100644, .jsonl, порты 80/443 — константы формата.

### 4. Журнал поисков — проверено
read audit-L1.md; glob ops/**, .omp/extensions/**, scripts/**; grep `a3ka/|odelixhq|/home/harness|/tmp/dev-harness-verify|/root|/var/lib|Complior-|ORCH_USER|ORCH_REPO|ORCH_SESS_GLOB`; grep AGENTS.md `agent_models|models|workflowPaths`; grep `gpt-|claude-|gemini-|glm-|minimax|anthropic|openai|zai|deepseek|https?://|localhost|127\.0\.0\.1` + IP-шаблон; grep `timeout|slot|tmux|port|/tmp/|workflowPaths`; grep install.sh ops.env/ORCH_*; grep metering_proxy/metering.json хост/порт; grep make_task/connect_project/path-guard/README `/tmp/|TMPDIR|dev-harness-worktrees|pointer`; grep profile_resolver workflowPaths; точечные read spawn-guard:210–370, orch-peak:20–90, orch-loop:1–160, orch-tablo, zamok:240–285/1320–1345, gitw:166–195, spawn_agent:272–295/562–584, orch_restart:110–156, README:360–421/708–717.

## Что придётся переделывать, если оставить
- Смена версии GPT-Sol в реестре не меняет EK_MODEL — правка общего гарда.
- Перенос checkout/пользователя, новый проект или переименование Complior-mob/back — правка литералов табло, группировки замка, spawn-guard.
- Изменение caps и части таймаутов — только через код.
- Потеря TMPDIR: манифесты и worktree заново, существующая ветка блокирует штатный повтор spawn.
- Маркер перезапуска: два разных ENV-имени у трёх участников.
