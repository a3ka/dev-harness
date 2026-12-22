# Карточка 275 — быстрый маршрут: порт почтового провайдера (postal) с синтетическим краем
КЛАСС РИСКА: быстрый
ЦЕЛЬ: заложить основу VERT-3 (R-1033, слово владельца R-1061): адаптер postal.adapter модели №25 — порт «котировка / отправка / сверка» внешнего почтового провайдера физических писем с исходами NOT_SUBMITTED / ACCEPTED / UNKNOWN / FAILED, строго на синтетическом краю (JSONL-приёмник), без реальных ключей, без реальной отправки и без допуска эффектов
КОД: server/infrastructure/providers/postal/adapter.js (новый), server/infrastructure/providers/postal/edge.js (новый, синтетический край), производные FILES.sha256 и provenance.json (штатная регенерация)
ТЕСТ: integration node tests/integration/275-postal-adapter.test.js (новый, синтетический край в файловой системе, без базы данных); целые lanes backend, checks и arch зелёные локально
SCOPE: только server/infrastructure/providers/postal/ и tests/ из строки КОД/ТЕСТ плюс штатные производные; migrations/*, docs/contracts/*, docs/architecture/*, architecture.lock.json, server/main.js, server/src/auth/*, server/infrastructure/billing/*, server/infrastructure/storage/*, app/application/*, чужие тесты и фикстуры не меняются

## Ограничения
Реальный провайдер (LetterXpress / Pingen) не выбран (модель: CANDIDATE_NOT_CONTRACTED): адаптер не содержит клиента реального провайдера, ключей и URL; режим LIVE отказывает именованным ADMISSION_BLOCKED, как профиль SYNTHETIC у service-mail (контракт 106).
Подключения в server/main.js нет (composition root на паузе R-1041): адаптер — фабрика, подключаемая позднее через инъекцию шва.
PAID перед SUBMITTED, оплата и Stripe — отдельный рисковый контракт; здесь оплата не моделируется, submit требует приложенное точное одобрение (поля exactApprovalFields) и котировку, а факт оплаты — внешний вход порта (флаг/ссылка), не логика.
Серверная генерация PDF (Gotenberg) — отдельная граница модели; порт принимает только дайджесты вложений и версию получателя, байтов документов не читает.
Новых таблиц, миграций и полей wire нет.
Класс и область объявлены в этой карточке самостоятельно: прозой и окружением они не подменяются.

## Приёмка
Тест 275 зелёный без пропусков (синтетический край, без БД); целые lanes backend, checks и arch зелёные локально до PR; затем отдельная ветка wip/275/implementer БЕЗ PR и БЕЗ влития в main до первого живого ответа ИИ на iPhone (R-1061); после снятия — PR, CI на head, один reviewer на тот же head, merge.
