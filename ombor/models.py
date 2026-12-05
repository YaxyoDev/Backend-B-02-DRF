from django.db import models
from mysite.models import Category

# Create your models here.

"""

class Category:


class Product:
name
description
category
price
quantity
status
created_at

"""

class Product(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.IntegerField()
    quantity = models.IntegerField()
    status = models.BooleanField(default=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    
