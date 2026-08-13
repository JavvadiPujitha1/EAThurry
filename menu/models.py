from django.db import models
from hotels.models import  Hotels

# Create your models here.
class Menu(models.Model):
    menu_id = models.IntegerField(primary_key=True)
    hotel = models.ForeignKey(Hotels, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=255)
    item_description = models.TextField()
    item_price = models.FloatField()
    item_image = models.ImageField(upload_to='menu_images/')
    item_category = models.CharField(max_length=50)
    item_is_available = models.BooleanField(default=True)
    item_quantity=models.IntegerField()


    def __str__(self):
        return self.item_name