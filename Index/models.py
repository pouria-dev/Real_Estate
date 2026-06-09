from django.db import models

class Property(models.Model):
    name = models.CharField(max_length=20 , help_text="max len 30")
    discription = models.TextField()
    image = models.ImageField(upload_to="\files\images" , blank=True)
    coast = models.IntegerField(default=None) 
    