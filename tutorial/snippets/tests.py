from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Snippet


class SnippetAPITests(APITestCase):
    def setUp(self):
        self.user_alina = User.objects.create_user(username='alina', password='alina123')
        self.user_ivan = User.objects.create_user(username='ivan', password='ivan123')
        self.snippet = Snippet.objects.create(
            title='Hello Python',
            code='print("Hello, DRF!")',
            linenos=True,
            language='python',
            style='friendly',
            owner=self.user_alina,
        )

    def test_api_root(self):
        response = self.client.get('/api/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('snippets', response.data)
        self.assertIn('users', response.data)

    def test_anonymous_can_read_snippets_and_highlight(self):
        list_resp = self.client.get(reverse('snippet-list'))
        self.assertEqual(list_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(list_resp.data['count'], 1)
        self.assertEqual(list_resp.data['results'][0]['owner'], 'alina')

        detail_resp = self.client.get(reverse('snippet-detail', args=[self.snippet.pk]))
        self.assertEqual(detail_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_resp.data['title'], 'Hello Python')

        highlight_resp = self.client.get(reverse('snippet-highlight', args=[self.snippet.pk]))
        self.assertEqual(highlight_resp.status_code, status.HTTP_200_OK)
        self.assertIn('text/html', highlight_resp['Content-Type'])
        self.assertIn('<html', highlight_resp.content.decode('utf-8'))

    def test_anonymous_cannot_create_update_or_delete(self):
        create_resp = self.client.post(
            reverse('snippet-list'),
            {'title': 'Anon', 'code': 'x = 1'},
            format='json',
        )
        self.assertEqual(create_resp.status_code, status.HTTP_403_FORBIDDEN)

        put_resp = self.client.put(
            reverse('snippet-detail', args=[self.snippet.pk]),
            {'title': 'Hacked', 'code': 'x = 2'},
            format='json',
        )
        self.assertEqual(put_resp.status_code, status.HTTP_403_FORBIDDEN)

        del_resp = self.client.delete(reverse('snippet-detail', args=[self.snippet.pk]))
        self.assertEqual(del_resp.status_code, status.HTTP_403_FORBIDDEN)

    def test_authenticated_user_can_create_and_owner_can_edit_delete(self):
        self.client.force_authenticate(user=self.user_alina)
        create_resp = self.client.post(
            reverse('snippet-list'),
            {
                'title': 'Sum function',
                'code': 'def add(a, b):\n    return a + b',
                'linenos': True,
                'language': 'python',
                'style': 'friendly',
            },
            format='json',
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_resp.data['owner'], 'alina')
        new_id = create_resp.data['id']

        update_resp = self.client.put(
            reverse('snippet-detail', args=[new_id]),
            {
                'title': 'Sum function v2',
                'code': 'def add(a, b): return a + b',
                'linenos': False,
                'language': 'python',
                'style': 'monokai',
            },
            format='json',
        )
        self.assertEqual(update_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(update_resp.data['title'], 'Sum function v2')

        delete_resp = self.client.delete(reverse('snippet-detail', args=[new_id]))
        self.assertEqual(delete_resp.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Snippet.objects.filter(pk=new_id).exists())

    def test_non_owner_cannot_edit_or_delete_snippet(self):
        self.client.force_authenticate(user=self.user_ivan)
        put_resp = self.client.put(
            reverse('snippet-detail', args=[self.snippet.pk]),
            {'title': 'Hijack', 'code': 'pass'},
            format='json',
        )
        self.assertEqual(put_resp.status_code, status.HTTP_403_FORBIDDEN)

        del_resp = self.client.delete(reverse('snippet-detail', args=[self.snippet.pk]))
        self.assertEqual(del_resp.status_code, status.HTTP_403_FORBIDDEN)

    def test_users_endpoint_is_read_only(self):
        list_resp = self.client.get(reverse('user-list'))
        self.assertEqual(list_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(list_resp.data['count'], 2)

        self.client.force_authenticate(user=self.user_alina)
        post_resp = self.client.post(reverse('user-list'), {'username': 'hacker'}, format='json')
        self.assertEqual(post_resp.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_pagination_page_size(self):
        for i in range(12):
            Snippet.objects.create(
                title=f'Snippet {i}',
                code=f'print({i})',
                owner=self.user_alina,
            )
        resp = self.client.get(reverse('snippet-list'))
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.data['count'], 13)
        self.assertEqual(len(resp.data['results']), 10)
        self.assertIsNotNone(resp.data['next'])
