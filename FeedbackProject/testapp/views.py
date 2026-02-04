from django.shortcuts import render
from testapp.forms import StudentForms
# Create your views here.
def home_view(request):
    form = StudentForms()
    return render(request,'testapp/index.html',{'form':form})
def Feedback_view(request):
    name =""
    submitted =False
    if request.method =="POST":
        form = StudentForms(request.POST)
        if form.is_valid():
            print("name:",form.cleaned_data['name'])
            print("roll:",form.cleaned_data['roll'])
            print("email :",form.cleaned_data['email'])
            print("Feedback: ",form.cleaned_data['feedback'])
            name = form.cleaned_data['name']
            submitted =True
    form = StudentForms()
    return render(request,'testapp/feedback.html',{'name':name,'submitted':submitted,'form':form})
