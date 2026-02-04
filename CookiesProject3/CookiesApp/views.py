from django.shortcuts import render
from CookiesApp.forms import LoginForm
# Create your views here.
def home_view(request):
    form  = LoginForm()
    return render(request,'testapp/index.html',{'form':form})

def datetime_view(request):
    print("cookies",request.GET['name'])
    name = request.GET['name']
    response=render(request,'testapp/date.html',{'name':name})
    response.set_cookie('name',name)
    return response

import datetime

def upadate_date_view(request):
    name = request.COOKIES.get('name')
    date = datetime.datetime.now()
    return render(request,'testapp/update.html',{'name':name,"date":date})