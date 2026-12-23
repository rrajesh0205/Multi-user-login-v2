import shutil
import tempfile
from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Article

MEDIA = tempfile.mkdtemp()


def picture(name):
    buffer = BytesIO()
    Image.new('RGB', (10, 10), 'red').save(buffer, 'PNG')
    return SimpleUploadedFile(name, buffer.getvalue(), content_type='image/png')


@override_settings(MEDIA_ROOT=MEDIA)
class MultipleImageTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def setUp(self):
        self.client.force_login(User.objects.create_user('writer', password='x'))

    def test_upload_show_and_remove(self):
        self.client.post(reverse('create'), {
            'title': 't', 'body': 'b', 'images': [picture('a.png'), picture('b.png')],
        })
        article = Article.objects.get()
        self.assertEqual(article.images.count(), 2)
        for name in ('home', 'reading'):
            page = self.client.get(reverse(name))
            for item in article.images.all():
                self.assertContains(page, item.image.url)

        first = article.images.first()
        self.client.post(reverse('article_edit', args=[article.pk]), {
            'title': 't', 'body': 'b', 'remove_images': [first.pk], 'images': [picture('c.png')],
        })
        self.assertEqual(article.images.count(), 2)
        self.assertFalse(article.images.filter(pk=first.pk).exists())

    def test_other_users_cannot_open_a_post(self):
        owner = User.objects.create_user('owner', password='x')
        article = Article.objects.create(author=owner, title='t', body='b')
        url = reverse('detail', args=[article.pk])
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.force_login(owner)
        self.assertEqual(self.client.get(url).status_code, 200)
