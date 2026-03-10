from django.db import models
from django.db import models
# Create your models here.
# yangilandi

class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name}"


class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.FloatField()
    deck = models.TextField()
    rasm = models.ImageField(upload_to="product/" , null=True , blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.name}"









