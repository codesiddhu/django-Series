from django.db import models
# Create your models here.
class ModelForm(models.Model):
    name = models.CharField(max_length=100)
    marks = models.IntegerField()
    address = models.TextField()


class Student(models.Model):
    name = models.CharField(max_length=30)
    marks = models.IntegerField()