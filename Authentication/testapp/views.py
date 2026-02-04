from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from testapp.forms import SignupForm
# Create your views here.
def Home_page_view(request):
    return render(request,'testapp/base.html')
def logout_view(request):
    return render(request,'testapp/logout.html')
from django.http import HttpResponseRedirect
def signup_view(request):
    form = SignupForm()
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return HttpResponseRedirect('/accounts/login/')
    return render(request, 'testapp/signup.html', {"form": form})

@login_required
def Home1_view(request):
    return render(request,'testapp/home.html')
@login_required
def java_page_view(request):
    return render(request,'testapp/java.html')
@login_required
def python_page_view(request):
    return render(request,'testapp/python.html')
@login_required
def aptitude_page_view(request):
    return render(request,'testapp/aptitude.html')