import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tutorial.settings')
django.setup()

from django.contrib.auth.models import User
from snippets.models import Snippet


def run():
    admin, _ = User.objects.get_or_create(
        username='admin',
        defaults={'is_staff': True, 'is_superuser': True, 'email': 'admin@example.com'},
    )
    admin.is_staff = True
    admin.is_superuser = True
    admin.set_password('admin')
    admin.save()

    alina, _ = User.objects.get_or_create(
        username='alina',
        defaults={'email': 'alina.novocelova2007@gmail.com'},
    )
    alina.set_password('alina123')
    alina.save()

    ivan, _ = User.objects.get_or_create(
        username='ivan',
        defaults={'email': 'ivan@example.com'},
    )
    ivan.set_password('ivan123')
    ivan.save()

    if Snippet.objects.count() == 0:
        samples = [
            {
                'title': 'Hello, World (Python)',
                'code': 'def hello(name="World"):\n    return f"Hello, {name}!"\n\nprint(hello("DRF"))',
                'linenos': True,
                'language': 'python',
                'style': 'friendly',
                'owner': alina,
            },
            {
                'title': 'Fibonacci Generator',
                'code': 'def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        yield a\n        a, b = b, a + b',
                'linenos': True,
                'language': 'python',
                'style': 'monokai',
                'owner': alina,
            },
            {
                'title': 'Fetch API (JavaScript)',
                'code': 'async function getSnippets() {\n  const res = await fetch("/api/snippets/");\n  return await res.json();\n}',
                'linenos': True,
                'language': 'javascript',
                'style': 'friendly',
                'owner': ivan,
            },
            {
                'title': 'SQL Active Users',
                'code': 'SELECT id, username, date_joined\nFROM auth_user\nWHERE is_active = 1\nORDER BY id;',
                'linenos': False,
                'language': 'sql',
                'style': 'default',
                'owner': ivan,
            },
            {
                'title': 'HTML Card Component',
                'code': '<div class="card">\n  <h2>Snippets API</h2>\n  <p>Powered by Django REST framework</p>\n</div>',
                'linenos': True,
                'language': 'html',
                'style': 'colorful',
                'owner': admin,
            },
        ]
        for item in samples:
            Snippet.objects.create(**item)

    print(f'Seed complete: users={User.objects.count()}, snippets={Snippet.objects.count()}')


if __name__ == '__main__':
    run()
