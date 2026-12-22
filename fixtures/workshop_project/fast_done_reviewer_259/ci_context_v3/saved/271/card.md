# Карточка 271 — быстрый маршрут: каналы pull/ack агента
КЛАСС РИСКА: быстрый
ЦЕЛЬ: включить два канала агента runState.pullWakeIntents и runState.ackWakeIntent (PENDING → SUPPLIED) для пути «агент забирает wake-intent и подтверждает» из слова владельца R-1008/R-1039
КОД: server/agent-owner-bindings.json, server/agent-owner-progress.json, server/src/agent-owner-composition.js (новый), server/main.js (только проводка владельцев), производные FILES.sha256, provenance.json, tests/architecture/*.json
ТЕСТ: e2e node tests/e2e/271-agent-owner-channels.test.js
SCOPE: только server/ и tests/ из строки КОД; app/application/**, migrations/*, architecture.lock.json, server/agent-owners.js, server/src/http.js, createAgentService и чужие тесты не меняются

## Ограничения
Остальные шесть каналов (claimActivation, acceptTransition, readCheckpoint, reconcileCommit, resolveClaim, readHistory) принадлежат контракту 269 и остаются PENDING.
Новых полей wire и новых таблиц нет; если рабочая цепочка pull → ack требует их, строка остаётся PENDING с именованным отказом, и это называется в докладе.
Полная постановка и приёмка — в задании implementer (task-file make_task), а не в карточке.
Порядок слияния: контракт 269 (PR реализации) вливается первым; 271 сводит строки bindings, progress и ожидания inventory с main при слиянии.
Класс и область объявлены в этой карточке самостоятельно: прозой и окружением они не подменяются.

## Приёмка
Сквозной e2e на живом PG18 зелёный без пропусков; целые lanes backend, checks и arch зелёные локально до PR; затем PR, CI на head, один reviewer на тот же head, merge и done_contract.sh.
