from django.shortcuts import render

# Create your views here.
def home_view(request):
    return render(request,'Testapp/base.html')

def movies_view(request):
    return render(request,'Testapp/movies.html')
def sports_view(request):
    return render(request,'Testapp/sports.html')
def politics_view(request):
    return render(request,'Testapp/politics.html')

