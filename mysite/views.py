from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import Contact_Serializers, Food_Serializer
from .models import Food, Category
from django.shortcuts import get_object_or_404
from django.db.models import Q

"""
POST - yaratish
PUT  - yangilash
DELETE - o'chirish
GET  - olish
"""

# 4-FBV (function based view)
@api_view(['GET'])
def get_status(request):
    return Response(
        {
            "status": True,
            "message": "API is working..."
        },
        status=status.HTTP_200_OK
    )

@api_view(['POST'])
def contact_api(request):
    json_form = Contact_Serializers(data=request.data)
    if json_form.is_valid():
        print(json_form.data)
        return Response(
            {
                "status": "Qabul qilindi!"
            },
            status=status.HTTP_201_CREATED
        )
    else:
        print(json_form.errors)
        return Response(
            {
                "error": json_form.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

# Food

@api_view(['GET'])
def food_list_api(request):
    foods = Food.objects.all()

    kategoriya = request.query_params.get("category")
    if kategoriya:
        category = get_object_or_404(Category, name=kategoriya)
        foods = foods.filter(category=category.id)
        if not foods:
            return Response(
                {
                    "message": "Ushbu kategoriya bo'yicha taomlar topilmadi!"
                },
                status=status.HTTP_404_NOT_FOUND
            )

    search_query = request.query_params.get("search_query")
    if search_query:
        foods = foods.filter(name__icontains=search_query)
        if not foods:
            return Response(
                {
                    "message": "Qidiruvga oid taom topilmadi!"
                },
                status=status.HTTP_404_NOT_FOUND
            )

    json_form = Food_Serializer(foods, many=True)
    return Response(
        json_form.data, status=status.HTTP_200_OK
    )

@api_view(['GET'])
def food_detail_api(request, id):
    food = get_object_or_404(Food, pk=id)
    json_form = Food_Serializer(food)
    return Response(
        json_form.data, status=status.HTTP_200_OK
    )

@api_view(['GET'])
def food_list_bycategory(request, category):
    foods = Food.objects.filter(category=category)
    if not foods:
        return Response(
            {
                "message": "Bu kategoriya bo'yicha topilmadi"
            },
            status=status.HTTP_404_NOT_FOUND
        )
    json_form = Food_Serializer(foods, many=True)
    return Response(
        json_form.data, 
        status=status.HTTP_200_OK
    )

@api_view(['POST'])
def create_food_api(request):
    new_food = request.data
    new_food_srl = Food_Serializer(data=new_food)
    if new_food_srl.is_valid():
        new_food_srl.save()
        return Response(
            new_food_srl.data, 
            status=status.HTTP_201_CREATED
        )
    else:
        return Response(
            new_food_srl.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['PUT'])
def update_food_api(request, id):
    food = get_object_or_404(Food, pk=id)
    data = request.data
    updated_food = Food_Serializer(food, data=data)
    if updated_food.is_valid():
        updated_food.save()
        return Response(
            updated_food.data,
            status=status.HTTP_200_OK
        )
    else:
        return Response(
            updated_food.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
