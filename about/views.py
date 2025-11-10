from django.shortcuts import render

# Create your views here.

def about(request):
    return render(request,'about.html')

def home(request):
    return render(request,'home.html')

def projects(request):
    return render(request,'Projects.html')

def contact(request):
    return render(request,'Contact.html')

def base(request):
    return render(request,'base.html')