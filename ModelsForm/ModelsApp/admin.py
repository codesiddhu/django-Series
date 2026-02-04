from django.contrib import admin
from ModelsApp.models import ModelForm
# Register your models here.

class ModelAdmin(admin.ModelAdmin):
    list_display =['name','marks','address']
admin.site.register(ModelForm,ModelAdmin)

from ModelsApp.models import Student
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name','marks']
admin.site.register(Student,StudentAdmin)