from rest_framework.serializers import ModelSerializer
from .models import Product

class Product_Serializer(ModelSerializer):
    class Meta:
        model = Product
        fields = ['pk', 'name', 'description', 'category', 'price', 'quantity', 'status', 'created_at']
    