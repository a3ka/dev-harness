ФОРК: 252-frozen186-actors
ВОПРОС: Разрешить адресно заменить ровно два обязательства frozen/contracts/186/3 §Предмет и последовательность п.4 (шаги 2–3 merge_architecture_pr.sh): вместо разных GitHub identity — три разных session-id автора ветки, critic и сливающего orchestrator по models_actual --tsv --bind; вместо GitHub review APPROVED — закоммиченный в dev-harness critic accept с OBJECT=точный headRefOid внешнего архитектурного PR, прочитанный из полного --evidence-ref, предка HEAD харнесса и origin/main, с настоящим check_sud_model? Прочие обязательства 186, полная литеральная модель critic, checkout/CI/baseline/L2/L3/head-pin и post-merge pin неизменны; узкая миграция старого door_probe/CLI роли включена в 252.
КЛАСС: воля-владельца
ПРИЗНАК: норма
МАРШРУТ: батч
ЗАВЕДЁН: 2026-12-10T19:33:16Z
АВТОР: openai-codex/gpt-6.1-sol
БЛОКИРУЕТ: да
ОТВЕЧЕНО: нет

## Рекомендация

Да: один аккаунт не является одним актором, а отдельные рабочая/critic/orchestrator сессии проверяемы. Вердикт в самом PR с OBJECT=его конечный head создаёт SHA-самоссылку; независимый коммит в харнессе её устраняет, не теряя точную привязку суда. У --evidence-ref нет произвольного доверия: он должен быть предком обоих разрешённых refs установки, вердикт читается Git plumbing-ом, не с диска проекта/рабочего дерева.

Слово владельца НЕ получено. Это запрос, не разрешение. Независимое подтверждение класса 029 в verdicts/consultant/252-frozen186-actors-klass-v<N>.md и полномочная строка freeze — за orchestrator/consultant; architect не самоподписывает подтверждение. До решения freeze блокирован.
