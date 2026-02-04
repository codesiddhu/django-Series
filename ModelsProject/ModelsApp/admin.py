from django.contrib import admin
from ModelsApp.models import EmployeeModels

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list =['emp','empid','dob','emp_address','emp_email']
admin.site.register(EmployeeModels,EmployeeAdmin)

