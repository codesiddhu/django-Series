import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FakerModules.settings')
import django
django.setup()
from faker import Faker
from random import *
from Fake.models import student 

def phone_gen():
    d1 = randint(6,9)
    num = ""+str(d1)
    for i in range(9):
        num += str(randint(0,9))
    return int(num)
for i in range(10):
    print(phone_gen())

def database():
    for i in range(100):
        fake =Faker() 
        froll =fake.random_int(min=1 , max=999)
        fname =fake.name()
        fmarks =fake.random_int(min=1 , max=100)
        femail =fake.email()
        faddr =fake.address()
        fmobile =phone_gen()
        student.objects.get_or_create(
            roll =froll,
            name =fname,
            marks =fmarks,
            addr =faddr,
            email =femail,
            mobile =fmobile
        )
database()

