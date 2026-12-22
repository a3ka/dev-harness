# Карточка 277 — быстрый маршрут: S3-совместимый нижний адаптер хранилища и presigned PUT с условной записью
КЛАСС РИСКА: быстрый
ЦЕЛЬ: заложить ворота пилота VERSIONED_STORAGE (reuse-adoption-plan §1–§2, R-0583, слово владельца R-1061): нижний порт objectStorage (head/read/delete по версии) и подписант uploadUrlSigner.signPut для S3-совместимого хранилища (AWS S3 eu-central-1 с Versioning и SSE-KMS; для синтетического стенда допустим Hetzner Object Storage) с условной записью If-None-Match: * и сверкой HTTP 412 по sha256/VersionId — ровно одна версия и одна квитанция
КОД: server/infrastructure/storage/s3-objects.js (новый), server/infrastructure/storage/presign.js (новый, SigV4 на node:crypto без SDK), производные FILES.sha256 и provenance.json (штатная регенерация)
ТЕСТ: integration node tests/integration/277-s3-adapter.test.js (новый; поддельный S3 на локальном HTTP-порту с пересчётом подписи SigV4, фиктивные учётные данные, без сети наружу и без базы данных); целые lanes backend, checks и arch зелёные локально
SCOPE: только server/infrastructure/storage/s3-objects.js, server/infrastructure/storage/presign.js и tests/ из строки КОД/ТЕСТ плюс штатные производные; server/infrastructure/storage/documents.js (зона 274), app/application/documents/*, migrations/*, docs/contracts/*, docs/architecture/*, architecture.lock.json, server/main.js, server/src/auth/*, server/infrastructure/billing/*, package.json и чужие тесты и фикстуры не меняются

## Ограничения
Модель №25: контракт container.s3 имеет статус DRAFT (общий вопрос с предметом 274, ждёт слова владельца V-0554): адаптер строится по существующим портам репозитория (форма objectStorage и signPut в documents.js, create-upload.js и тесте e2e 233) и не правит их; если форма порта расходится с этой карточкой, расхождение называется первой строкой доклада, а не подгоняется.
Реальных учётных данных, ключей KMS и реального бакета в репозитории нет и не появится: подписант получает учётные данные и endpoint инъекцией; в тестах только фиктивные значения. Подпись SigV4 считается на node:crypto, SDK и новые зависимости не добавляются.
Условная запись: If-None-Match: * входит в подписываемые заголовки; повторный PUT той же ссылки получает 412, который трактуется как идемпотентная сверка уже записанного объекта по sha256/VersionId, а не как ошибка; конфликтующий объект — отказ с именованным кодом. Поведение If-None-Match при включённом Versioning у AWS и Hetzner не проверено: фиксируется как допущение в докладе.
Подключения в server/main.js нет (composition root на паузе R-1041); documents.js и приём документов остаются за предметом 274.
Класс и область объявлены в этой карточке самостоятельно: прозой и окружением они не подменяются.

## Приёмка
Тест 277 зелёный без пропусков; целые lanes backend, checks и arch зелёные локально до PR; затем отдельная ветка wip/277/implementer БЕЗ PR и БЕЗ влития в main до первого живого ответа ИИ на iPhone (R-1061); после снятия — PR, CI на head, один reviewer на тот же head, merge.
