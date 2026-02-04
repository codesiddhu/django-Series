from django.shortcuts import render
from ModelsApp.models import ModelForm
from ModelsApp.forms import ModelsFormData
# Create your views here.
def home(request):
    form = ModelForm.objects.all()
    return render(request,'testapp/index.html',{'forms':form})


def Forms_data_view(request):
    data = ModelsFormData()
    name =''
    submitted = False
    if request.method =='POST':
        data =ModelsFormData(request.POST)
        if data.is_valid():
            print('name',data.cleaned_data['name'])
            print('marks ',data.cleaned_data['marks'])
            print('address',data.cleaned_data['address'])
            name = data.cleaned_data['name']
            submitted = True
            data.save(commit=True)
            print("records are  succesfully here.............")

    data = ModelsFormData()
    return render(request,'testapp/index.html',context={'data':data,'name':name,'submitted':submitted})


from ModelsApp.forms import StudentForm
def student_view(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            print(" name of student : ",form.cleaned_data['name'])
            print("scores  : ",form.cleaned_data['marks'])
            form.save(commit=True)
            print('Record inserted into DB successfully.....')
    form = StudentForm()
    return render(request,'testapp/std.html',{'form':form})