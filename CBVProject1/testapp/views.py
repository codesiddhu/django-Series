from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import View
from django.views.generic import TemplateView
# Create your views here.
class HelloWorld(View):
    def get(self,request):
        return HttpResponse("<h1>HelloWorld </h1>")
class TemplateView(TemplateView):
    template_name = 'testapp/index.html'
#context based
class TemplatesView2(TemplateView):
    template_name = "testapp/index2.html"
    def get_context_data(self,**kewards):
        context=super().get_context_data(**kewards)
        context['name'] = "siddhu"
        context['age'] = "22"
        context['salary'] = "40000"
        return context
 