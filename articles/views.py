from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.core.files.storage import default_storage
from django.http import FileResponse, Http404
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Article, ArticleImage
from .forms import PostForm


class ArticleListView(LoginRequiredMixin, ListView):
    model = Article
    template_name = 'home.html'

    # 1. Only show posts belonging to the logged-in user
    def get_queryset(self):
        return Article.objects.filter(author=self.request.user).prefetch_related('images')


class ArticleDetailView(LoginRequiredMixin, DetailView):
    model = Article
    template_name = 'detail.html'

    # Other users' posts give a 404, so their existence isn't revealed
    def get_queryset(self):
        return Article.objects.filter(author=self.request.user)


class CreatePostView(LoginRequiredMixin, CreateView):
    model = Article
    form_class = PostForm
    template_name = 'create.html'
    success_url = reverse_lazy('home')

    # 2. Automatically set the author to the logged-in user before saving
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class ArticleUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Article
    form_class = PostForm
    template_name = 'create.html'
    success_url = reverse_lazy('home')

    # 3. Prevent other users from editing posts they don't own
    def test_func(self):
        article = self.get_object()
        return self.request.user == article.author


class ArticleDelete(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Article
    template_name = 'delete.html'
    success_url = reverse_lazy('home')

    # 4. Prevent other users from deleting posts they don't own
    def test_func(self):
        article = self.get_object()
        return self.request.user == article.author


class ArticleAboutView(ListView):
    model = Article
    template_name = 'about.html'


class ArticleReadingView(ListView):
    model = Article
    template_name = 'reading.html'

    def get_queryset(self):
        return Article.objects.filter(author=self.request.user).prefetch_related('images')


# Serve an uploaded image only to the user who owns the post it belongs to
def protected_media(request, path):
    owns_it = (
        ArticleImage.objects.filter(image=path, article__author=request.user).exists()
        or Article.objects.filter(img=path, author=request.user).exists()
    )
    if not owns_it or not default_storage.exists(path):
        raise Http404

    response = FileResponse(default_storage.open(path, 'rb'))
    response['Cache-Control'] = 'private, no-store'
    return response
