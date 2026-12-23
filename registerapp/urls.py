from django.contrib.auth.views import LoginView
from django.urls import path
from . import views

urlpatterns = [
    path('login', LoginView.as_view(template_name='login.html', redirect_authenticated_user=True), name='login'),
    path('register', views.register, name='register'),
    path('logout', views.logout, name='logout'),
    path('scene1', views.scene1, name='scene1'),
    path('scene2', views.scene2, name='scene2'),
    path('scene3', views.scene3, name='scene3'),
    path('scene4', views.scene4, name='scene4'),
]
