# Snippets API (Django REST framework)

Учебный REST API проект для создания, хранения и подсветки фрагментов кода (сниппетов) на базе Django и Django REST framework.

## Запуск проекта

1. Активировать виртуальное окружение и установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```
2. Применить миграции (при необходимости) и запустить сервер разработки:
   ```bash
   cd tutorial
   python manage.py migrate
   python manage.py runserver
   ```
3. Адреса в браузере:
   - API Root: http://127.0.0.1:8000/api/
   - Список сниппетов: http://127.0.0.1:8000/api/snippets/
   - Пользователи: http://127.0.0.1:8000/api/users/
   - Панель администратора: http://127.0.0.1:8000/admin/

## Тестовые учетные записи

- Администратор: `admin` / `admin`
- Пользователь 1: `alina` / `alina123`
- Пользователь 2: `ivan` / `ivan123`

## Тестирование

- Автотесты Django / DRF:
  ```bash
  cd tutorial
  python manage.py test
  ```
- В папке `postman/` находятся коллекция запросов с автотестами (`Snippets_API.postman_collection.json`), файлы окружений и `snippets_data.json` для Collection Runner.
