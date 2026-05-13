# Motion Community

MVP-основа SaaS-платформы Motion Community с двумя приложениями:

- `apps/web` — frontend на `Next.js 16 + TypeScript + Tailwind + Framer Motion`
- `apps/api` — backend-каркас на `FastAPI` с модульными роутами, схемами и SQLAlchemy-моделями

## Что уже реализовано

- премиальный dark-tech лендинг с hero, направлениями, проектами и тарифами;
- auth-экраны и onboarding;
- пользовательский кабинет: dashboard, roadmap, tasks, AI Mentor, teams, projects, portfolio, settings;
- admin-зона: overview, users, tasks, projects;
- backend API-структура под контракт из ТЗ;
- SQLAlchemy-модели под основные сущности платформы;
- in-memory store для быстрых мок-ответов API в MVP-режиме.

## Структура

```txt
apps/
  web/
    src/app
    src/components
    src/lib
  api/
    app/api/routes
    app/core
    app/db
    app/models
    app/schemas
    app/services
```

## Запуск frontend

```bash
cd apps/web
npm install
npm run dev
```

Production-проверка:

```bash
cd apps/web
npm run lint
npm run build
```

## Запуск backend

Установите зависимости:

```bash
cd apps/api
python -m pip install -r requirements.txt
```

Запуск сервера:

```bash
cd apps/api
uvicorn app.main:app --reload
```

Документация API будет доступна по адресу:

```txt
http://127.0.0.1:8000/docs
```

## Важное допущение текущего MVP

Frontend уже production-собирается и использует мок-данные.
Backend пока работает как структурированный scaffold с in-memory store, чтобы можно было быстро перейти к следующему этапу: подключению PostgreSQL, Alembic, JWT-логики, Redis и реального AI provider.
