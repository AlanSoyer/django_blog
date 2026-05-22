from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('article/<int:article_id>/', views.show_article, name='article'),
    path('login/', views.loginPage, name='login'),
    path('register/', views.registerPage, name='register'),
    path('me/', views.me, name='me'),
    path('logout/', views.doLogout, name='logout'),
    path('delete_comment/<int:comment_id>/', views.delete_comment, name='delete_comment'),
]