from django.db import models

# Create your models here.
class Hotels(models.Model):
    hotel_id=models.CharField(max_length=15,primary_key=True)
    hotel_name=models.CharField(max_length=30)
    hotel_description=models.CharField(max_length=40)
    hotel_address=models.CharField(max_length=50)
    hotel_phone=models.CharField(max_length=40)
    hotel_image=models.ImageField(upload_to='hotel_images/')
    hotel_rating=models.FloatField()
    hotel_cusine=models.CharField(max_length=25)
    hotel_is_open=models.BooleanField(default=True)

    def __str__(self):
        return self.hotel_name

