from django.shortcuts import render,redirect
from testapp.forms import StudentForms
# Create your views here.
from django.contrib import messages
def Student_view(request):
    forms_data = StudentForms()
    mydict = {
        "forms":forms_data
    }
    return render (request,"Testapp/Forms.html",{"form":forms_data})

def student_input_view(request):
    submitted = False
    name = ''
    if request.method == 'POST':
        form = StudentForms(request.POST)
        if form.is_valid():
            print('Form validation success and print data')
            print('Name:',form.cleaned_data['name'])
            print('marks:', form.cleaned_data['marks'])
            print('adress:', form.cleaned_data['address'])
            name = form.cleaned_data['name']
            
            submitted = True
    form = StudentForms()
    return render(request,'Testapp/forms2.html', {'form':form,'submitted':submitted,'name':name})
