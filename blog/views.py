from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from .models import Article, Comment
from .forms import LoginForm, RegisterForm, CommentForm


# главная страница (список статей)
def home(request):
    articles = Article.objects.all()
    return render(request, 'blog/home.html', {'articles': articles})


# страница "О сайте"
def about(request):
    return render(request, 'blog/about.html')


# страница одной статьи (с комментариями)
def show_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            if request.user.is_authenticated:
                comment = form.save(commit=False)
                comment.article = article
                comment.name = request.user.username
                comment.save()
                return redirect('article', article_id=article_id)
            else:
                return redirect('login')
    else:
        form = CommentForm()

    return render(request, 'blog/article.html', {
        'article': article,
        'comments': article.comments.all(),
        'form': form
    })


# личный кабинет
def me(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'blog/me.html', {'user': request.user})


# выход из аккаунта
def doLogout(request):
    logout(request)
    return redirect('login')


# страница входа (авторизация)
def loginPage(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user is not None:
                login(request, user)
                return redirect('me')
            else:
                form.add_error(None, 'Неверные данные!')
    return render(request, 'blog/login.html', {'form': form})


# страница регистрации
def registerPage(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    return render(request, 'blog/register.html', {'form': form})

def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    article_id = comment.article.id
    if request.user.is_authenticated and request.user.username == comment.name:
        comment.delete()
    return redirect('article', article_id=article_id)