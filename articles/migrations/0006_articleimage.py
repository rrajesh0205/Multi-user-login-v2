from django.db import migrations, models
import django.db.models.deletion


def copy_existing_images(apps, schema_editor):
    """Give every existing post its current picture in the new table."""
    Article = apps.get_model('articles', 'Article')
    ArticleImage = apps.get_model('articles', 'ArticleImage')
    db = schema_editor.connection.alias
    for article in Article.objects.using(db).exclude(img=''):
        ArticleImage.objects.using(db).create(article=article, image=article.img.name)


class Migration(migrations.Migration):

    dependencies = [
        ('articles', '0005_article_author'),
    ]

    operations = [
        migrations.CreateModel(
            name='ArticleImage',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(upload_to='pics')),
                ('article', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='images', to='articles.article')),
            ],
            options={'ordering': ['pk']},
        ),
        migrations.RunPython(copy_existing_images, migrations.RunPython.noop),
    ]
