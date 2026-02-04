from django.shortcuts import render
from django.http import HttpResponse
from FPtestapp.forms import FilterForms
# Create your views here.
def Filter_data_view(request):
    return HttpResponse(request,"<h1>sidhdu<h1>")
from FPtestapp.models import FilterModel 
def data_view(request):
    data = FilterModel.objects.all()
    name = ""
    submit  =False
    if request.method =='POST':
        form =FilterForms(request.POST)
        if form.is_valid():
            print("name : ",form.cleaned_data['name'])
            print('subjects : ',form.cleaned_data['subject'])
            print('dept : ',form.cleaned_data['dept'])
            print("date: ",form.cleaned_data['date'])
            name = form.cleaned_data['name']
            submit = True
            form.save(commit=True)
            

    form = FilterForms()

    return render(request,'testapp/fp.html',{'data':data,'form':form,'name':name,'submit':submit})

