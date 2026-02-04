from django.db import models

# Create your models here.
class EmployeeModel(models.Model):
    empId = models.IntegerField()
    empName =models.CharField(max_length=60)
    empEmail = models.EmailField()
    empAddress = models.TextField()
    
