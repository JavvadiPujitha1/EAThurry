from django.db import models
from accounts.models import Account
from menu.models import Menu


# Create your models here.

class Cart(models.Model):
    user = models.ForeignKey(Account, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username


class CartItems(models.Model):
    user = models.ForeignKey(Account, on_delete=models.CASCADE)
    item = models.ForeignKey(Menu, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)