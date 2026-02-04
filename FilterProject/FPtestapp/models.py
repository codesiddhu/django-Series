from django.db import models

# Create your models here.
class FilterModel(models.Model):
    name = models.CharField(max_length=10)
    subject = models.CharField(max_length=10)
    dept = models.CharField(max_length=10)
    date = models.DateField()