from django.shortcuts import render
from django.http import HttpResponse
from Fake.models import student
# Create your views here.
def data(request):
    mydata =student.objects.all()
    
    return render(request,'Testapp/data.html',{"mydata":mydata})