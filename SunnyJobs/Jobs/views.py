from django.shortcuts import render
from Jobs.models import HyderabadJobs
from Jobs.models import BangaloreJobs
from Jobs.models import ChennaiJobs
# Create your views here.
def jobs_views(request):
    return render(request,"Testapp/index.html")

def hyderabad_jobs(request):
    jobs = HyderabadJobs.objects.all()
    return render(request,"Testapp/hyderabad.html",{"jobs":jobs})

def bangloore_jobs(request):
    bangloore_jobs = BangaloreJobs.objects.all()
    return render(request,"Testapp/Bangloore.html",{"bangloore_jobs":bangloore_jobs})
def chennai_jobs(request):
    chennai_jobs = ChennaiJobs.objects.all()
    return render(request,"Testapp/Chennai.html",{"chennai_jobs":chennai_jobs})      