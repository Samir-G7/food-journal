from django.db import models

class veges (models.Model):
    name = models.CharField(max_length = 30,null = False,blank = False)
    image = models.ImageField(upload_to = 'recipe')
    description = models.TextField(null = False,blank= False)
