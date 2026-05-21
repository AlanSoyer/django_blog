from django.shortcuts import render, redirect
from .models import Article
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, RegisterForm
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

# страница пользователя
def me(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'blog/me.html', {'user': request.user})

# выход
def doLogout(request):
    logout(request)
    return redirect('login')

# страница входа
def loginPage(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request, username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user is not None:
                login(request, user)
                return redirect('me')
            else:
                form.add_error(None, 'Неверные данные!')
    return render(request, 'blog/login.html', {'form': form})

# регистрация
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