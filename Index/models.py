from django.db import models

class Property(models.Model):
    name = models.CharField(max_length=20 , help_text="max len 30")
    metrage = models.FloatField(default=0.0 ,verbose_name=(_("متراژ")))
    
    discription = models.TextField()
    image = models.ImageField(upload_to="\files\images" , blank=True)
    coast = models.IntegerField(default=None) 
    
    