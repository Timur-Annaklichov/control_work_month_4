from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Movie, Genre
from .forms import MovieForm

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'CineBoard/movie_list.html', {'movies': movies})


@login_required
def movie_add(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save(commit=False)
            movie.created_by = request.user
            movie.save()
            form.save_m2m()
            return redirect('movie_list')
    else:
        form = MovieForm()

    return render(request, 'CineBoard/movie_form.html', {'form': form})


@login_required
def movie_edit(request, pk):
    movie = get_object_or_404(Movie, pk=pk)

    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm(instance=movie)

    return render(request, 'CineBoard/movie_form.html', {'form': form, 'movie': movie})


@login_required
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    movie.delete()
    return redirect('movie_list')


def movie_search(request):
    query = request.GET.get('q')
    movies = Movie.objects.filter(title__icontains=query) if query else []
    return render(request, 'CineBoard/movie_list.html', {'movies': movies})
