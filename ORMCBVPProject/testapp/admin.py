from django.contrib import admin
from testapp.models import BookModel
# Register your models here.
class BookAdminModel(admin.ModelAdmin):
    list_display = ["books","author","title","price"]
admin.site.register(BookModel,BookAdminModel)