from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from articles.models import Article


class LoginToBlogTests(TestCase):
    def setUp(self):
        self.article = Article.objects.create(title='First post', body='Hello')

    def test_every_blog_page_requires_login(self):
        for name, args in [('home', []), ('reading', []), ('create', []),
                           ('detail', [self.article.pk]), ('article_edit', [self.article.pk]), ('delete', [self.article.pk])]:
            url = reverse(name, args=args)
            self.assertRedirects(self.client.get(url), f'/login?next={url}')
        self.client.post(reverse('delete', args=[self.article.pk]))
        self.assertTrue(Article.objects.exists())

    def test_register_login_blog_logout(self):
        details = {'first_name': 'A', 'last_name': 'B', 'username': 'tester', 'email': 'a@example.com',
                   'password1': 'pw-For-tests-1', 'password2': 'pw-For-tests-1'}
        self.assertRedirects(self.client.post('/register', details), '/scene4')

        response = self.client.post('/login', {'username': 'tester', 'password': 'wrong'})
        self.assertContains(response, 'Wrong username or password')

        response = self.client.post('/login', {'username': 'tester', 'password': 'pw-For-tests-1'}, follow=True)
        self.assertRedirects(response, '/')
        self.assertContains(response, 'First post')
        self.assertContains(response, 'Logout (tester)')

        for name, args in [('reading', []), ('create', []), ('detail', [self.article.pk]),
                           ('article_edit', [self.article.pk]), ('delete', [self.article.pk])]:
            self.assertContains(self.client.get(reverse(name, args=args)), 'Logout (tester)')

        self.assertRedirects(self.client.get('/logout'), '/login')
        self.assertRedirects(self.client.get('/'), '/login?next=/')

    def test_login_does_not_redirect_to_other_sites(self):
        User.objects.create_user('tester', password='pw-For-tests-1')
        response = self.client.post('/login?next=https://evil.example/', {'username': 'tester', 'password': 'pw-For-tests-1'})
        self.assertRedirects(response, '/')
