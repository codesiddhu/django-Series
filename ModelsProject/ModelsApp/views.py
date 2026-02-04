from django.shortcuts import render
from .models import EmployeeModels
# Create your views here.
def employee_list(request):
    employees = EmployeeModels.objects.all()
    return render(request, 'testapp/index.html', {'employees': employees})