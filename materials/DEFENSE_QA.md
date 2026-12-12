# Подготовка к защите работы: Проект «Snippets» (Django REST framework + Postman)

Ниже собраны ключевые вопросы преподавателя по методическому пособию, коду проекта и тестированию API, а также краткие точные ответы.

---

## 1. Основы Django REST framework и сериализация

**Вопрос 1. Что такое REST API и зачем нужен Django REST framework (DRF)?**  
REST (Representational State Transfer) — архитектурный стиль взаимодействия клиента и сервера через протокол HTTP с использованием стандартных методов (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) и форматов данных (чаще всего JSON). DRF — надстройка над Django, предоставляющая сериализаторы, классы представлений, маршрутизаторы, аутентификацию, права доступа, пагинацию и веб-интерфейс Browsable API.

**Вопрос 2. Что такое сериализация и десериализация? В чём разница между `Serializer` и `ModelSerializer`?**  
Сериализация — преобразование сложных объектов Python/моделей Django (QuerySet) в форматы передачи данных (JSON). Десериализация — обратное преобразование входящих данных в проверенные объекты/модели после валидации (`is_valid()`).  
- `Serializer` требует ручного описания всех полей и методов `create()`, `update()`.  
- `ModelSerializer` автоматически генерирует поля и стандартные реализации `create()` и `update()` на основе указанной модели `Meta.model` и списка полей `Meta.fields`.

**Вопрос 3. Чем `HyperlinkedModelSerializer` отличается от `ModelSerializer`?**  
`HyperlinkedModelSerializer` использует гиперссылки (URL) для связей между ресурсами вместо первичных ключей (`id`):
1. По умолчанию включает поле `url` (`HyperlinkedIdentityField`), а поле `id` можно добавить явно в `fields`.
2. Для связей вместо `PrimaryKeyRelatedField` применяется `HyperlinkedRelatedField(view_name=...)`.
3. В проекте для ссылки на HTML-подсветку используется `HyperlinkedIdentityField(view_name='snippet-highlight', format='html')`.

---

## 2. Объекты Request / Response и представления (Views)

**Вопрос 4. Чем `rest_framework.request.Request` и `Response` отличаются от стандартных `HttpRequest` и `HttpResponse`?**  
- `Request` расширяет `HttpRequest` и добавляет атрибут `request.data`, который умеет парсить тело не только `POST`-форм, но и JSON/YAML/XML для `POST`, `PUT`, `PATCH`.
- `Response` (наследник `TemplateResponse`) принимает необработанные Python-данные и сам рендерит их в нужный формат (JSON или HTML для браузера) на основе заголовка `Accept` или суффикса формата (`.json`).

**Вопрос 5. Как эволюционировали представления в проекте (главы 2–7)?**  
1. **Обычные FBV (`@csrf_exempt`)** с ручным вызовом `JSONParser` и `JsonResponse` (глава 2).
2. **FBV с `@api_view`** с использованием `Request`, `Response`, именованных кодов `status.HTTP_*` и `format_suffix_patterns` (глава 3).
3. **CBV на основе `APIView`**, разделяющие логику по методам `get`, `post`, `put`, `delete` (глава 4).
4. **Миксины (`ListModelMixin`, `CreateModelMixin`, ...) + `GenericAPIView`** и затем готовые **`generics.ListCreateAPIView` / `RetrieveUpdateDestroyAPIView`** (глава 4).
5. **Наборы представлений (`ViewSets`)**: `ReadOnlyModelViewSet` для пользователей и `ModelViewSet` для сниппетов + `@action` для `highlight` (глава 7).

**Вопрос 6. Зачем нужны `ViewSet` и `DefaultRouter`?**  
`ViewSet` объединяет логику списка и детального объекта в одном классе с действиями (`list`, `create`, `retrieve`, `update`, `partial_update`, `destroy`), а также позволяет добавлять кастомные действия через `@action`.  
`DefaultRouter` автоматически генерирует все стандартные URL-маршруты для зарегистрированных `ViewSet` и сам создаёт корневое представление `API Root` (`/api/`).

---

## 3. Модель, подсветка кода, аутентификация и права доступа

**Вопрос 7. Как в модели `Snippet` реализована подсветка синтаксиса?**  
Используется библиотека **Pygments**: в переопределённом методе `save()` модели `Snippet` выбирается лексер (`get_lexer_by_name(self.language)`), создаётся `HtmlFormatter` с нужным стилем (`self.style`) и номерами строк (`linenos='table'`), после чего `highlight()` сохраняет готовый HTML в поле `highlighted`. В `SnippetViewSet.highlight` используется `StaticHTMLRenderer`, чтобы отдавать чистый HTML, а не JSON.

**Вопрос 8. Как устроена привязка сниппета к автору и ограничение прав доступа?**  
- В `Snippet` есть поле `owner = models.ForeignKey('auth.User', related_name='snippets', on_delete=models.CASCADE)`.
- В `SnippetSerializer` поле объявлено как `owner = serializers.ReadOnlyField(source='owner.username')` — оно отображается в ответе, но не изменяется клиентом напрямую.
- При создании сниппета в `SnippetViewSet` переопределён метод `perform_create(self, serializer)`: вызывается `serializer.save(owner=self.request.user)`.
- Используются два класса прав: `permissions.IsAuthenticatedOrReadOnly` (анонимам только безопасные методы `GET/HEAD/OPTIONS`) и кастомный `IsOwnerOrReadOnly` (`has_object_permission` проверяет `obj.owner == request.user` для небезопасных методов).

**Вопрос 9. Какие способы аутентификации используются по умолчанию в DRF?**  
`SessionAuthentication` (через сессию браузера и `/api-auth/login/` в Browsable API) и `BasicAuthentication` (передача логина и пароля в заголовке `Authorization: Basic ...` при запросах из Postman или скриптов).

**Вопрос 10. Как настроена пагинация в проекте?**  
В `tutorial/settings.py` в словаре `REST_FRAMEWORK` заданы `'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination'` и `'PAGE_SIZE': 10`. Ответ списка возвращает поля `count`, `next`, `previous` и `results`.

---

## 4. Тестирование API в Postman и деплой на PythonAnywhere

**Вопрос 11. Какие возможности Postman использовались для тестирования API?**  
- **Collection & Folders** — разделение запросов на `Requests` и автотесты `Tests`.
- **Environment variables** — `{{baseUrl}}`, `{{username}}`, `{{password}}`, `{{snippetId}}` для переключения между локальным сервером и PythonAnywhere.
- **Tests (Postman Sandbox)** — проверки `pm.test`, статус-кодов (`200`, `201`, `204`, `403`, `404`), передача созданного `id` в `pm.environment.set('snippetId', jsonData.id)` между запросами, валидация JSON-схемы библиотекой `tv4`.
- **Collection Runner + Data file (`snippets_data.json`)** — пакетный запуск автотестов и параметризованный прогон по массиву данных.

**Вопрос 12. Какие шаги необходимы для развёртывания Django-проекта на PythonAnywhere?**  
1. Клонировать проект и создать виртуальное окружение с установкой `requirements.txt`.
2. Выполнить `manage.py migrate` и `manage.py collectstatic` (при настроенном `STATIC_ROOT`).
3. Настроить `ALLOWED_HOSTS` в `settings.py`.
4. Во вкладке **Web** создать приложение (Manual configuration), указать путь к virtualenv, путь к `tutorial` в Source code, маппинг `/static/` -> `staticfiles`, прописать `DJANGO_SETTINGS_MODULE = 'tutorial.settings'` в **WSGI configuration file** и нажать **Reload**.
