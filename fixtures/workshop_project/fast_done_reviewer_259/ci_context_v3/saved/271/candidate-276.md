# Карточка 276 — быстрый маршрут: порт файлового сканера (ClamAV) с локальным краем
КЛАСС РИСКА: быстрый
ЦЕЛЬ: заложить ворота пилота FILE_SCANNING (reuse-adoption-plan §2, R-0583, слово владельца R-1061): адаптер порта сканирования версии файла через ЛОКАЛЬНЫЙ clamd (UNIX-сокет, протокол INSTREAM), с исходами CLEAN / INFECTED / UNAVAILABLE / UNCONFIRMED и fail-closed правилом: только явное «OK» даёт CLEAN, всё прочее оставляет версию в карантине
КОД: server/infrastructure/scanning/adapter.js (новый), server/infrastructure/scanning/clamd-edge.js (новый, клиент INSTREAM по UNIX-сокету), производные FILES.sha256 и provenance.json (штатная регенерация)
ТЕСТ: integration node tests/integration/276-scanner-adapter.test.js (новый; поддельный clamd на реальном UNIX-сокете во временном каталоге, без сети и без базы данных); целые lanes backend, checks и arch зелёные локально
SCOPE: только server/infrastructure/scanning/ и tests/ из строки КОД/ТЕСТ плюс штатные производные; migrations/*, docs/contracts/*, docs/architecture/*, architecture.lock.json, server/main.js, server/src/auth/*, server/infrastructure/billing/*, server/infrastructure/storage/*, app/application/*, app/config/documents.js, чужие тесты и фикстуры не меняются

## Ограничения
Модель №25: исполнитель файлов без сети и без учётных данных — сканер обязан быть локальным процессом или сокетом; TCP-адрес (host:port) в конфигурации отказывает именованным SCANNER_ENDPOINT_NOT_LOCAL до обращения к краю.
Адаптер выдаёт только свидетельство (вердикт, дайджест объекта, версия сигнатур если сообщена, время по инжектированным часам) и НИКОГДА не пишет решение о версии документа: переход QUARANTINED → ACCEPTED/REJECTED принадлежит зачисленной роли по неизменяемому свидетельству (app/application/documents/set-quarantine.js, не меняется).
Подключения в конвейер и в server/main.js нет (composition root на паузе R-1041, носитель свидетельства в модели не объявлен — вопрос L3 владельцу): адаптер — фабрика с инъекцией края и часов, без таблиц и миграций.
Реального clamd и сигнатур в репозитории нет: ворота FILE_SCANNING закрываются развёрнутым ClamAV с обновляемыми сигнатурами (слово владельца и инфраструктура), не этой карточкой.
Класс и область объявлены в этой карточке самостоятельно: прозой и окружением они не подменяются.

## Приёмка
Тест 276 зелёный без пропусков; целые lanes backend, checks и arch зелёные локально до PR; затем отдельная ветка wip/276/implementer БЕЗ PR и БЕЗ влития в main до первого живого ответа ИИ на iPhone (R-1061); после снятия — PR, CI на head, один reviewer на тот же head, merge.
