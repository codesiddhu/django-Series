from django.shortcuts import render
from FormApp.forms import StudentForm
# Create your views here.
def home(request):
    return render(request,'testapp/forms.html')

def Forms_view(request):
    forms =StudentForm()
    return render(request,'testapp/forms.html',context={'forms':forms})