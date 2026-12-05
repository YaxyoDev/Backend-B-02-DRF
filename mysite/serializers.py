from rest_framework.serializers import (
    ModelSerializer, Serializer,
    CharField, EmailField,
    ValidationError
)

from .models import Food

emaillar = [
    "yaxyo@gmail.com",
    "ibrohim@gmail.com",
    "aziz@gmail.com",
    "mexroj@gmail.com",
]

class Contact_Serializers(Serializer):
    name = CharField()
    email = EmailField()
    message = CharField()

    def validate_name(self, value):
        uzunlik = len(value)
        if uzunlik < 5:
            raise ValidationError("Ism uzunligi 5 tadan kam bo'lmasligi kerak!")    
        else:
            return value

    def validate_email(self, value):
        if value in emaillar:
            raise ValidationError("Email oldin ro'yxatdan o'tgan!")
        else:
            return value

"""
{
"name": "",
"email": "",
"message": ""
}

"""

# Food

class Food_Serializer(ModelSerializer):
    class Meta:
        model = Food
        fields = ['id', 'name', 'category', 'price', 'rating']


"""
{
"name": "",
"category": 0,
"price": 0,
"rating": 0
}
"""
