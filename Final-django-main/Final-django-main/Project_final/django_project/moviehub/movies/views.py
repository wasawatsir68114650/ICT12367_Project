from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from django.contrib.auth.decorators import login_required

@login_required
def movie_list(request):
    query = request.GET.get('q')
    genre = request.GET.get('genre')

    movies = Movie.objects.all()

    if query:
        movies = movies.filter(title__icontains=query)
    if genre:
        movies = movies.filter(genre__icontains=genre)

    return render(request, 'movies/movie_list.html', {'movies': movies})


def add_movie(request):
    if request.method == 'POST':
        Movie.objects.create(
            title=request.POST['title'],
            genre=request.POST['genre'],
            release_year=request.POST['release_year'],
            description=request.POST['description'],
            rating=request.POST['rating']
        )
        return redirect('movie_list')

    return render(request, 'movies/add_movie.html')


def edit_movie(request, id):
    movie = get_object_or_404(Movie, id=id)

    if request.method == 'POST':
        movie.title = request.POST['title']
        movie.genre = request.POST['genre']
        movie.release_year = request.POST['release_year']
        movie.description = request.POST['description']
        movie.rating = request.POST['rating']
        movie.save()
        return redirect('movie_list')

    return render(request, 'movies/edit_movie.html', {'movie': movie})


def delete_movie(request, id):
    movie = get_object_or_404(Movie, id=id)

    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')

    return render(request, 'movies/delete_movie.html', {'movie': movie})
from django.contrib.auth import authenticate, login, logout

def login_view(request):
    error = None

    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user is not None:
            login(request, user)
            return redirect('movie_list')
        else:
            error = "Username หรือ Password ไม่ถูกต้อง"

    return render(request, 'movies/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')

from django.contrib.auth.models import User

def register_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            error = "รหัสผ่านไม่ตรงกัน"
        elif User.objects.filter(username=username).exists():
            error = "Username นี้มีอยู่แล้ว"
        else:
            User.objects.create_user(username=username, password=password1)
            return redirect('login')

    return render(request, 'movies/register.html', {'error': error})

def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    return render(request, 'movies/movie_detail.html', {'movie': movie})