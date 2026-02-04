from django.shortcuts import render

# Create your views here.
def news_info(request):
    type ="news_info"
    mydict ={
        "type":type
    }
    return  render(request,"Testapp/index.html",mydict)
def movies(request):
    type ="movies"
    mydict ={
        "type":type
    }
    return render(request,'Testapp/news.html',mydict)
def sports(request):
    type ="sports"
    mydict ={
        "type":type
    }
    return render(request,"Testapp/news.html",mydict)
def politics(request):
    type ="politcs"
    mydict ={
        "type":type
    }
    return render(request,"Testapp/news.html",mydict)