from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.index, name='index'),
    path('', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('<int:pk>', views.ChapterRead.as_view(), name='chapterRead'),
    path('search/', views.search, name='search'),

    # Добавьте другие URL-шаблоны здесь
]
