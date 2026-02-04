from django.shortcuts import render
from django.views.generic import ListView
from testapp.models import BookModel
# Create your views here.
class BookList_view(ListView):
    model = BookModel
    template_name="testapp/books.html"
    context_object_name ="books"



