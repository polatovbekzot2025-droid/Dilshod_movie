from django.shortcuts import render, get_object_or_404
from .forms import RegistrationForm,LoginForm,ReviewForm
from django.contrib.auth import login,logout
from .models import Movie,Actor,Comment
from django.shortcuts import render,redirect
from django.contrib import messages
from django.db.models import Q
def homepage(request):
    films=Movie.objects.all()
    context={'films':films,}
    return render(request,'homepage.html',context=context,)


def actors_view(request):
    actor = Actor.objects.all()
    return render(request, 'actors.html', {'actors': actor})


def registration(request):
    if request.method == 'POST':
        forms = RegistrationForm(request.POST)
        if forms.is_valid():
            user = forms.save()
            login(request, user)
            return redirect('homepage')
    else:
        forms = RegistrationForm()  

    return render(request, 'reg.html', {'form': forms})

def shigiw(request):
    if request.method == 'POST':
        logout(request)
        return redirect('homepage')
    return redirect('homepage')

def logging_in(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('homepage')
        else:
            messages.error(request,'Неверный логин или пароль')
    else:
        form = LoginForm()
    context = {'form': form}
    return render(request, 'login.html', context)



def detail(request, id):
    film = get_object_or_404(Movie, id=id)
    comments = Comment.objects.filter(movie=film).order_by('-created_at')
    
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Войди в акаунт, чтобы оставить комментарий.')
        
        form = ReviewForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.movie = film
            comment.save()
            return redirect('detail', id=id)
    else:
        form = ReviewForm()
    
    context = {
        'film': film,
        'comments': comments,
        'form': form
    }
    return render(request, 'detail.html', context)
