from django.shortcuts import render
from testapp.models import Movie
# Create your views here.
def index_view(request):
    movies_data =Movie.objects.all()
    return render(request,'Testapp/index.html',{'movies':movies_data})

from testapp.forms import MovieForm
def add_movie_view(request):
    form = MovieForm()
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save(commit = True)
            return index_view(request)
    return render(request,'Testapp/add.html',{'form':form})