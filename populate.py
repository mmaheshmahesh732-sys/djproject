import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djproject.settings')
import django
django.setup()

from testapp.models import HydJobs, BloreJobs, ChennaiJobs, PuneJobs
from faker import Faker
import random

fake = Faker('en_IN')

def phonenumbergen():
    d1 = random.randint(7, 9)
    num = '+' + str(d1)
    for i in range(9):
        num = num + str(random.randint(0, 9))
    return num  # String return chey, int kadu

def populate(n):
    models = [HydJobs, BloreJobs, ChennaiJobs, PuneJobs]
    
    for model in models:
        for i in range(n):
            fdate = fake.date_between(start_date='-30d', end_date='today')
            fcompany = fake.company()
            ftitle = random.choice(['Python Developer', 'Java Developer', 'React Dev', 'Data Analyst', 'DevOps Engineer'])
            feligibility = random.choice(['B.Tech', 'M.Tech', 'Any Degree', 'MCA'])
            faddress = fake.address()
            femail = fake.company_email()
            fphonenumber = phonenumbergen()
            
            model.objects.create(
                date=fdate,
                company=fcompany,
                title=ftitle,
                eligibility=feligibility,
                address=faddress,
                email=femail,
                phonenumber=fphonenumber
            )
        print(f'{n} jobs added to {model.__name__}')

if __name__ == '__main__':
    print('Populating script started...')
    num = int(input('Enter number of jobs to add for each city: '))
    populate(num)
    print('Populating complete!')
    