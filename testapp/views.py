from django.shortcuts import render
from testapp.models import HydJobs, BloreJobs, PuneJobs, ChennaiJobs

# Create your views here.

def index(request):
    return render(request, 'testapp/index.html')

def hydjobs(request):
    jobs_list = HydJobs.objects.all()
    my_dict = {'jobs_list': jobs_list}
    return render(request, 'testapp/hydjobs.html', context=my_dict)

def blorejobs(request):
    jobs_list = BloreJobs.objects.all()
    my_dict = {'jobs_list': jobs_list}
    return render(request, 'testapp/blorejobs.html', context=my_dict)

def punejobs(request):
    jobs_list = PuneJobs.objects.all()
    my_dict = {'jobs_list': jobs_list}
    return render(request, 'testapp/punejobs.html', context=my_dict)

def chennaijobs(request):
    jobs_list = ChennaiJobs.objects.all()
    my_dict = {'jobs_list': jobs_list}
    return render(request, 'testapp/chennaijobs.html', context=my_dict)