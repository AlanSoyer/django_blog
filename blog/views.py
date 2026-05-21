from django.shortcuts import render
from .models import Article

def home(request):
    articles = Article.objects.all()
    return render(request, 'blog/home.html', {'articles': articles})

def about(request):
    return render(request, 'blog/about.html')

def show_article(request, article_id):
    article = Article.objects.get(id=article_id)
    return render(request, 'blog/article.html', {'article': article})