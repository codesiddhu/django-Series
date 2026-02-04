from django.db import models

# Create your models here.
class HyderabadJobs(models.Model):
    
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    salary = models.CharField(max_length=100)
    description = models.TextField()
    Eligible = models.CharField(max_length=255)
    email  = models.EmailField()
    phone = models.CharField(max_length=10)

class BangaloreJobs(models.Model):
    
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    salary = models.CharField(max_length=100)
    description = models.TextField()
    Eligible = models.CharField(max_length=255)
    email  = models.EmailField()
    phone = models.CharField(max_length=10)
class ChennaiJobs(models.Model):
    
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    salary = models.CharField(max_length=100)
    description = models.TextField()
    Eligible = models.CharField(max_length=255)
    email  = models.EmailField()
    phone = models.CharField(max_length=10)