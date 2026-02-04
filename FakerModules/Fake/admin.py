from django.contrib import admin
from Fake.models import student
# Register your models here.
class studentmodel(admin.ModelAdmin):
    list_display = ['roll','name','marks','addr','email','mobile']
admin.site.register(student,studentmodel)