from django.db import models

class veges (models.Model):
    CATEGORY_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snacks', 'Snacks'),
    ]

    name = models.CharField(max_length = 30,)
    image = models.ImageField(upload_to = 'recipe')
    description = models.TextField()
    date = models.DateTimeField(auto_now_add = True)
    calories = models.IntegerField(default=0)
    protein = models.IntegerField(default=0)
    carbs = models.IntegerField(default=0)
    fats = models.IntegerField(default=0)
    category = models.CharField(
        max_length=20,
        default = 'breakfast',
        choices=CATEGORY_CHOICES
    )
