# Образ backend Complior (CMP-BCK-128). Контекст сборки — корень репозитория:
#   docker build -f Dockerfile -t complior-back:<тег> .
# Node 24.22.0 по digest; npm ci только по lock (без fallback на npm install); non-root; SIGTERM — процессу Node.
# В образ не попадают: .env*, история git, тесты (свои и опубликованные внутри зависимостей), скрипты разработки,
# tests/historical-server/ (mock/SYNTHETIC), docs/ (только рантайм нужен), донор.
# Конфигурация — переменными окружения (configuration.example.md). DDL при старте нет: миграции —
# отдельное задание релиза (server/infrastructure/migrations, CMP-BCK-132).

FROM node:24.22.0-bookworm-slim@sha256:a5f4366e834695d5f363b920c104953a535d3a9864d1bdf74566a0ebe01daee5 AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev --ignore-scripts --no-audit --no-fund \
 && find node_modules -depth -type d \( -name test -o -name tests -o -name __tests__ -o -name mock -o -name mocks \
      -o -name .cache -o -name .github \) -exec rm -rf {} + \
 && find node_modules -type f \( -name '.env*' -o -name '*.test.js' -o -name '*.test.cjs' -o -name '*.test.mjs' \
      -o -name '*.spec.js' -o -name '*.spec.cjs' -o -name '*.spec.mjs' -o -name '*.test.ts' -o -name '*.test-d.ts' \) -delete

FROM node:24.22.0-bookworm-slim@sha256:a5f4366e834695d5f363b920c104953a535d3a9864d1bdf74566a0ebe01daee5
ENV NODE_ENV=production
WORKDIR /app
COPY --from=deps --chown=root:root /app/node_modules ./node_modules
COPY --chown=root:root package.json package-lock.json .node-version structure-policy.json ./
COPY --chown=root:root server ./server
COPY --chown=root:root app ./app
USER node
EXPOSE 8080
ENV HOST=0.0.0.0 PORT=8080
CMD ["node", "server/main.js"]
