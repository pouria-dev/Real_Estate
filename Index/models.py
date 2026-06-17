from django.db import models
from django.db import models
from django.conf import settings

class Property(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='properties',
        null=True, 
        blank=True
    )

    name = models.CharField(
        max_length=100,
        verbose_name="عنوان آگهی"
    )

    area = models.FloatField(
        verbose_name="متراژ"
    )

    description = models.TextField(
        verbose_name="توضیحات"
    )

    image = models.ImageField(
        upload_to="properties/images/",
        blank=True,
        null=True
    )
    
    city = models.CharField(
        max_length=50 , 
        verbose_name="شهر",
        blank=True , 
        null= True)



    price = models.PositiveBigIntegerField(
        verbose_name="قیمت" , 
        default=0000
    )
    
    suggestion = models.BooleanField(default=False) 

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
    
    
class PropertyImage(models.Model):
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(
        upload_to="properties/images/"
    )

    def __str__(self):
        return f"Image for {self.property.name}"