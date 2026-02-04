import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SunnyJobs.settings')

import django
django.setup()

import django
django.setup()
from faker import Faker
from Jobs.models import BangaloreJobs
from random import *
fake =Faker()
def phone_gen():
    d1 = fake.random_int(6,9)
    num = str(d1)
    for _ in range(9):
        d = fake.random_int(0,9)
        num+=str(d)
    return num
def populate(n):
    for _ in range(n):

        ftitle = fake.random_element(elements=('Software Engineer','Data Scientist','Web Developer','System Analyst','Network Engineer','Database Administrator','IT Support Specialist','Cybersecurity Analyst'))
        fcompany = fake.random_element(elements=("Tcs","infosys","Wipro","Hcl","Cognizant","Accenture","Capgemini","L&T Infotech"))
        flocation = fake.random_element(elements=("Banglore","Indiranagar","Koramangala","HSR Layout","BTM Layout","Electronic City","Whitefield","Yelahanka"))
        fsalary = fake.random_element(elements=("3 LPA","4 LPA","5 LPA","6 LPA","7 LPA","8 LPA","9 LPA","10 LPA"))
        fdescription = fake.text(max_nb_chars=200)
        fEligible = fake.random_element(elements=("B.Tech","M.Tech","B.Sc","M.Sc","BCA","MCA","BBA","MBA"))
        femail = fake.email()
        fphone = phone_gen()
        jobs = BangaloreJobs.objects.get_or_create(
            title=ftitle,
            company=fcompany,
            location=flocation,
            salary=fsalary,
            description=fdescription,
            Eligible=fEligible,
            email=femail,
            phone=fphone
        )
n =int(input("Enter number of records to be inserted: "))
populate(n)
print(f"{n} records inserted successfully")