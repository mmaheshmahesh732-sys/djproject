from django.db import models


# Create your models here.

# Hyderabad Jobs Model
class HydJobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    eligibility = models.CharField(max_length=100)
    address = models.CharField(max_length=200)  
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)  

    def __str__(self):
        return f"{self.title} - {self.company}"  

# Bangalore Jobs Model
class BloreJobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    eligibility = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.title} - {self.company}"

# Chennai Jobs Model
class ChennaiJobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    eligibility = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.title} - {self.company}"

# Pune Jobs Model
class PuneJobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    eligibility = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.title} - {self.company}"