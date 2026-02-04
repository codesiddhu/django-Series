from django.shortcuts import render

# Create your views here.
def Page_count_view(request):
    print("count of the cookies ",request.COOKIES)
    count = int(request.COOKIES.get('count',0))
    count = count+1
    response = render(request,'testapp/cookies.html',{'count':count})
    response.set_cookie('count',count)
    return response