from django.shortcuts import render

# Create your views here.
def home_view(request):
    count =request.session.get('count',0)
    count = count+1
    request.session['count'] = count
    request.session.set_expiry(120)
    return render(request,'testapp/index.html',{'count':count})