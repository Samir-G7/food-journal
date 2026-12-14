from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def addmeal(request):
    return render(request,'addmeal.html')