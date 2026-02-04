from django.shortcuts import render
from testapp.forms import LoginForm


# Create your views here.
def home_view(request):
    form = LoginForm()
    return render(request,'testapp/index.html',{"form":form})

def Login_details_view(request):
   
    name =request.GET.get('name')
    password = request.GET.get('password')
    response = render(request,'testapp/login.html',{'name':name,'password':password})
    if name:
        response.set_cookie('name',name)
    if password:
        response.set_cookie('password',password)
    return response