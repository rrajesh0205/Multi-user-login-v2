from django.contrib import admin

from .models import Article, ArticleImage


class ArticleImageInline(admin.TabularInline):
    model = ArticleImage
    extra = 1


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    exclude = ('img',)  # replaced by the images below
    inlines = [ArticleImageInline]
