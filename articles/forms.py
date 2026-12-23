from django import forms
from django.db import transaction
from django.utils.html import format_html

from .models import Article, ArticleImage


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleImageField(forms.ImageField):
    """An ImageField that accepts several files and validates each one."""

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('widget', MultipleFileInput(attrs={'accept': 'image/*'}))
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        clean_one = super().clean
        if isinstance(data, (list, tuple)):
            return [clean_one(f, initial) for f in data]
        one = clean_one(data, initial)
        return [one] if one else []


class ImageChoiceField(forms.ModelMultipleChoiceField):
    def label_from_instance(self, obj):
        return format_html('<img src="{}" alt="{}" width="120">', obj.image.url, obj.image.name)


class PostForm(forms.ModelForm):
    images = MultipleImageField(
        required=False,
        label='Images related to the content (you can select several)',
    )
    remove_images = ImageChoiceField(
        queryset=ArticleImage.objects.none(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label='Tick any current images you want to remove',
    )

    class Meta:
        model = Article
        fields = ('title', 'body')
        labels = {'title': 'Give some title to this post', 'body': 'Brief description of the post'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk and self.instance.images.exists():
            self.fields['remove_images'].queryset = self.instance.images.all()
        else:
            del self.fields['remove_images']

    @transaction.atomic
    def save(self, commit=True):
        article = super().save(commit=commit)
        if commit:
            for image in self.cleaned_data.get('remove_images', []):
                image.delete()
            for upload in self.cleaned_data['images']:
                ArticleImage.objects.create(article=article, image=upload)
        return article
