from django.db import models

# Create your models here.
class BookModel(models.Model):
    books =models.CharField(max_length=20)
    author = models.CharField(max_length=20)
    title = models.CharField(max_length=20)
    price = models.PositiveIntegerField()