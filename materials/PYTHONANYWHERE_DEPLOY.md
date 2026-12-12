# Развертывание проекта Snippets (DRF) на PythonAnywhere

Инструкция составлена по официальному руководству:
https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/

## Шаг 1. Загрузка проекта на PythonAnywhere

Откройте **Bash console** на [pythonanywhere.com](https://www.pythonanywhere.com/) и клонируйте репозиторий (или загрузите архив):

```bash
git clone https://github.com/alinaN964/snippets_alina.git ~/snippets_alina
cd ~/snippets_alina
```

## Шаг 2. Создание виртуального окружения и установка зависимостей

```bash
mkvirtualenv --python=/usr/bin/python3.12 snippets-venv
pip install -r requirements.txt
```

*(Если используете `venv` вместо `virtualenvwrapper`)*:
```bash
python3.12 -m venv ~/.virtualenvs/snippets-venv
source ~/.virtualenvs/snippets-venv/bin/activate
pip install -r requirements.txt
```

## Шаг 3. Миграции, суперпользователь и статика

```bash
cd ~/snippets_alina/tutorial
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

Для корректной работы в `tutorial/tutorial/settings.py` уже настроены:
- `ALLOWED_HOSTS = ['*']` (рекомендуется уточнить до `['<username>.pythonanywhere.com']` для продакшена)
- `STATIC_URL = '/static/'`
- `STATIC_ROOT = BASE_DIR / 'staticfiles'`

## Шаг 4. Настройка Web-приложения (раздел Web)

1. Перейдите во вкладку **Web** -> **Add a new web app**.
2. Выберите **Manual configuration** (НЕ «Django» wizard!) и **Python 3.12**.
3. В блоке **Virtualenv** укажите путь:
   `/home/<username>/.virtualenvs/snippets-venv`
4. В блоке **Code -> Source code** укажите:
   `/home/<username>/snippets_alina/tutorial`
5. В блоке **Static files** добавьте соответствие:
   - URL: `/static/`
   - Directory: `/home/<username>/snippets_alina/tutorial/staticfiles`
6. Откройте **WSGI configuration file** и замените содержимое на (подставив своё имя пользователя вместо `YOUR_USERNAME` — см. `pythonanywhere_wsgi_example.py`):

```python
import os
import sys

path = '/home/YOUR_USERNAME/snippets_alina/tutorial'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'tutorial.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

7. Нажмите зелёную кнопку **Reload `<username>.pythonanywhere.com`**.

## Шаг 5. Проверка работы после деплоя

- `https://<username>.pythonanywhere.com/api/` — корневая точка входа DRF API (`users`, `snippets`)
- `https://<username>.pythonanywhere.com/api/snippets/` — список сниппетов (JSON / Browsable API)
- `https://<username>.pythonanywhere.com/api/snippets/1/highlight/` — HTML-подсветка кода (Pygments)
- `https://<username>.pythonanywhere.com/api/users/` — список пользователей
- `https://<username>.pythonanywhere.com/admin/` — панель администратора Django
- Для проверки через **Postman** выберите окружение `postman/Snippets_PythonAnywhere.postman_environment.json` и укажите ваш домен в `baseUrl`.
