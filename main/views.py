from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def home(request):
    return render(request,'home.html')
def addmeal(request):
    if request.method == 'POST':
        data = request.POST
        receipe_name = data.get('name')
        receipe_description = data.get('description')
        receipe_image = request.FILES.get('image')
        receipe_category = data.get('category')
        receipe_calories = data.get('calories')
        receipe_fat = data.get('fat')
        receipe_protein = data.get('protein')
        receipe_carbs = data.get('carbs')

        veges.objects.create(
            name = receipe_name,
            description = receipe_description,
            image = receipe_image,
            category = receipe_category,
            calories = receipe_calories,
            fats = receipe_fat,
            protein = receipe_protein,
            carbs = receipe_carbs
        )
        print("Successfull")

        return redirect('/add-meal/')
    return render(request,'addmeal.html')