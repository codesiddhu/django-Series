from django.shortcuts import render
from testapp.models import EmpModels

from testapp.forms import EmpForm
# Create your views here.
def home_view(request):
    data = EmpModels.objects.all()
    return render(request,'testapp/index.html',{'data':data})


def EmpForm_view(request):
    form = EmpForm()
    return render(request,'testapp/emp.html',{'form':form})
