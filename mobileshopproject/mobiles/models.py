from django.db import models


class Mobile(models.Model):
    """One mobile phone stored in the shop inventory."""

    model_name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    colour = models.CharField(max_length=50)
    price = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.brand} {self.model_name}"
