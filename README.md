# Snippets API

Учебный REST API для хранения фрагментов кода. Django хранит пользователей и записи, Django REST framework принимает запросы и выдаёт JSON, а Pygments создаёт HTML с подсветкой синтаксиса.

## Запуск

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
cd tutorial
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe seed_data.py
..\.venv\Scripts\python.exe manage.py runserver
```

После запуска откройте http://127.0.0.1:8000/api/. Оттуда доступны `/api/snippets/` и `/api/users/`. HTML-подсветка записи с id 1: `/api/snippets/1/highlight/`. Вход в Browsable API: `/api-auth/login/`; Django Admin: `/admin/`.

База SQLite не публикуется. Команда `migrate` создаёт пустую базу, а `seed_data.py` добавляет учебные записи и три демонстрационных аккаунта: `admin/admin`, `alina/alina123`, `ivan/ivan123`. Скрипт повторно задаёт этим пользователям пароли, поэтому он предназначен только для локального показа, не для рабочего сервера.

## Что проверить

Анонимный пользователь читает список и отдельный сниппет, но не может его изменить. Вошедший пользователь создаёт запись; владелец может её редактировать и удалять. Чужую запись изменить нельзя. Список разбит на страницы по 10 элементов. Код прав находится в `snippets/permissions.py`, представления — в `snippets/views.py`, сериализаторы — в `snippets/serializers.py`. Маршруты создаёт `DefaultRouter`.

Автотесты: из папки `tutorial` выполните `..\.venv\Scripts\python.exe manage.py test` (семь тестов). В `postman/` лежат коллекция запросов и окружения для ручной проверки. В `materials/` — отчёт, инструкция по развёртыванию и подробная теория для защиты и отдельный тренажёр из 60 вопросов с ответами (Markdown и DOCX).