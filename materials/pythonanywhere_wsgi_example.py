import os
import sys

# Путь к каталогу tutorial внутри репозитория на PythonAnywhere:
# замените YOUR_USERNAME на ваше имя пользователя PythonAnywhere
path = '/home/YOUR_USERNAME/snippets_alina/tutorial'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'tutorial.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
