from django.contrib import admin
from testapp.models import EmpModels
# Register your models here.
class EmpModelAdmin(admin.ModelAdmin):
    list_display= ['name','email','dob','address']

admin.site.register(EmpModels,EmpModelAdmin)