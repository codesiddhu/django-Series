import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ORMfbv.settings')

import django
django.setup()

from testapp.models import EmployeeModel
from faker import Faker
from random import *

fake = Faker()

def data(n):
    for i in range(n):
        fid = randint(1000,9999)
        fname = fake.name()
        femail = fake.email()
        faddress = fake.city()
        values =EmployeeModel.objects.get_or_create(
            empId =fid,
            empName =fname,
            empEmail =femail,
            empAddress =faddress

        )

emp = int(input("enter the recordes you have : "))


data(emp)

print(f"successfully inserted into mysql Server :.....................")