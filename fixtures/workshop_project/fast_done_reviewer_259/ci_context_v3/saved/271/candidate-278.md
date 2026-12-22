# Карточка 278 — быстрый маршрут: счёт воронки AG-207S из существующих таблиц (только чтение)
КЛАСС РИСКА: быстрый
ЦЕЛЬ: реализовать строку плана «Аналитика воронки» (reuse-adoption-plan §1, VERT-2, слово консультанта m5163): один read-only SQL-счёт четырёх шагов «загрузка → карточка → открытие цитаты → черновик» по существующим таблицам с разрезом по scope; только агрегаты, без новых таблиц, колонок и операций wire, без идентификаторов документов, адресов получателей и текста писем
КОД: tests/tools/funnel_counts.sql (новый, один read-only запрос), tests/tools/funnel_counts.js (новый, тонкий запуск запроса и печать счётчиков), производные FILES.sha256 и provenance.json (штатная регенерация)
ТЕСТ: e2e node tests/e2e/278-funnel-counts.test.js (новый; синтетические строки через штатные таблицы на живом PG18, счёт по двум scope без утечки между ними)
SCOPE: только tests/tools/funnel_counts.sql, tests/tools/funnel_counts.js и tests/e2e/278-funnel-counts.test.js плюс штатные производные; migrations/*, docs/contracts/*, docs/architecture/*, architecture.lock.json, server/*, app/*, чужие тесты и фикстуры не меняются

## Ограничения
Профиль модели stage-one analytics: «PostgreSQL scoped funnel»; запрещено считать и выводить байты документа, текст письма, email, номер полиса, session replay. В выводе только число и scope_id; document_id, run_id, получатели, дайджесты и текст — нет.
Шаг 1 «загрузка»: app.document_storage_receipt (разбивка по app.document_release.to_state). Шаг 2 «карточка»: app.post_item и подтверждённые поля в app.post_observation_decision. Шаг 4 «черновик»: app.run_checkpoint (draft_digest не пуст) и ответы ассистента в app.conversation_message; личный почтовый черновик — честный ноль «NO_WRITER» (писателей app.mailbox_draft в репозитории нет).
Шаг 3 «открытие цитаты»: носителя нет ни в таблицах, ни в модели (app.turn_citation_projection — PLANNED_EXTENSION): отчёт печатает NOT_MEASURED со ссылкой на границу модели и ничего не выдумывает; запись события открытия цитаты — отдельный рисковый предмет после слова владельца о модели.
Запрос выполняется оператором под суперпользователем или ролью с BYPASSRLS (счёт по всем scope), в приложении не подключается и в server/main.js не регистрируется; никаких GRANT, ролей и политик не добавляется.
Класс и область объявлены в этой карточке самостоятельно: прозой и окружением они не подменяются.

## Приёмка
Тест 278 зелёный без пропусков на живом PG18; целые lanes backend, checks и arch зелёные локально до PR; затем отдельная ветка wip/278/implementer БЕЗ PR и БЕЗ влития в main до первого живого ответа ИИ на iPhone (R-1044/R-1061); после снятия — PR, CI на head, один reviewer на тот же head, merge.
