from django.db import models

# Create your models here.
class EmployeeModels(models.Model):
    emp =models.CharField(max_length=30)
    empid =models.PositiveBigIntegerField()
    dob =models.DateField()
    emp_address =models.TextField()
    emp_email =models.EmailField()
def __str__(self):
    return self.emp