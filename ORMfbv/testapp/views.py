from testapp.models import EmployeeModel
from testapp.forms import EmpForm
from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
def home_view(request):
    data = EmployeeModel.objects.all()
    return render(request,'testapp/index.html',{"data":data})

def Update_view(request):

    form  = EmpForm()
    if request.method =="POST":
        form = EmpForm(request.POST)
        if form.is_valid():
            
            form.save(commit=True)
        return redirect("/")
    return render(request,'testapp/update.html',{'form':form})

def delete_view(request, id):
    emp = EmployeeModel.objects.get(empId =id)
    emp.delete()
    return redirect('/')

def create_view(request, id):
    emp = get_object_or_404(EmployeeModel, empId=id)

    if request.method == "POST":
        form = EmpForm(request.POST, instance=emp)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = EmpForm(instance=emp)

    return render(request, 'testapp/create.html', {'form': form})

