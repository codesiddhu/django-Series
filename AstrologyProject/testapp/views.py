from django.shortcuts import render
import datetime
import random
# Create your views here.
def home_views(request):
    msg_list = [
        'The golden days ahead',
        'Better to sleep more time even in classroom',
        'Tomorrow will be the best of your life',
        'Tomorrow is the perfect day to propose ur GF',
        'Very soon you will get job'
    ]
    time = datetime.datetime.now()
    hours = int(time.strftime('%H'))
    if hours <=12:
        s = 'Good morning'
    elif hours<=16:
        s ='good Afternoon'
    else:
        s ='good night'
    
    names_list = ['Sunny','Katrina','Kareena','Deepika','Ritika','Radhika','Lilly']

    name = random.choice(msg_list)
    msg = random.choice(names_list)
    mydict = {
        'name':name,
        'msg':msg,
        'time':time,
        'wish':s
    }
    return render(request,'testapp/astrology.html',mydict)