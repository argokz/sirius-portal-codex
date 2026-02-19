# Sirius TGID-07 Corporate Site

Корпоративный многостраничный сайт для компании «Сириус»:
- Frontend: Nuxt 3 + Vuetify (только используемые компоненты в plugin-регистрации)
- Backend: FastAPI + PostgreSQL
- CRM-кабинет сотрудников для управления контентом/медиа/заявками

## Структура
- `/frontend` — публичный сайт и CRM UI
- `/backend` — API, авторизация, контент, заявки
- `/docker-compose.yml` — локальный Postgres и backend

## 1. Быстрый старт backend

```bash
cd /Users/hatboy/Projects/tgid-site/backend
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Или через Docker:

```bash
cd /Users/hatboy/Projects/tgid-site
docker compose up -d postgres backend
```

API: `http://localhost:8000`

## 2. Быстрый старт frontend

```bash
cd /Users/hatboy/Projects/tgid-site/frontend
npm install
npm run dev
```

Frontend: `http://localhost:3000`

## 3. Данные доступа CRM

По умолчанию (задаются в `backend/.env`):
- Login: `admin@itwin.kz`
- Password: `ChangeMe123!`

## 4. Реализовано
- Многостраничный сайт: Главная, Моделирование, Паспортизация и ГИС, Эксплуатация, Web-версия, Контакты, Демо
- SEO/OG/Twitter мета-теги, canonical, favicon, meta для Facebook/WhatsApp
- Форма заявки на демо и контактная форма (сохранение в БД)
- CRM сотрудников:
  - Авторизация JWT
  - Редактирование контентных блоков
  - Управление медиа (ссылки на изображения/видео)
  - Просмотр и обработка статусов заявок
- Адаптивный интерфейс на Vuetify

## 5. Важные примечания
- Для продакшена обязательно смените `SECRET_KEY` и пароль администратора.
- Хранение файлов медиа сейчас через URL. Если нужно загрузка файлов в S3/MinIO, добавим отдельный upload-сервис.
