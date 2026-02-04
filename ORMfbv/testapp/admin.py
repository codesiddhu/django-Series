from django.contrib import admin
from testapp.models import EmployeeModel
# Register your models here.
class EmployeeModelsAdmin(admin.ModelAdmin):
    list_display =['empId','empName','empEmail','empAddress']

admin.site.register(EmployeeModel,EmployeeModelsAdmin)
