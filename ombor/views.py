from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Product
from mysite.models import Category
from .serializer import Product_Serializer
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly

# GET ->
# POST -> 
# PUT ->
# PATCH ->
# DELETE ->

# 1. function based view

@api_view(['GET'])
def product_list_api(request):
    products = Product.objects.all()

    category = request.query_params.get("category")
    if category:
        ctg_id = Category.objects.filter(name=category).first()
        if ctg_id:
            products = products.filter(category=ctg_id.id)
            if not products:
                return Response(
                    {
                        "message": "Bu kategoriya bo'yicha products topilmadi!"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )
        else:
            return Response(
                {
                    "message": "Bunday kategoriya topilmadi"
                },
                status=status.HTTP_404_NOT_FOUND
            )

    min_price = request.query_params.get("min_price")
    if min_price:
        products = products.filter(price__gte=min_price)

    max_price = request.query_params.get("max_price")
    if max_price:
        products = products.filter(price__lte=max_price)

    json_form = Product_Serializer(products, many=True)
    return Response(
        json_form.data, status=status.HTTP_200_OK
    )

# # detail 
@api_view(['GET'])
def product_detail_api(request, id):
    product = get_object_or_404(Product, pk=id)
    json_form = Product_Serializer(product)
    return Response(
        json_form.data, status=status.HTTP_200_OK
    )

# # create
@api_view(['POST'])
def product_create_api(request):
    data = request.data
    json_form = Product_Serializer(data=data)
    if json_form.is_valid():
        json_form.save()
        return Response(
            json_form.data,
            status=status.HTTP_201_CREATED
        )
    else:
        return Response(
            json_form.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

# update

# delete

# 2. APIView -> Low Based Class View

# get
# post
# put
# delete

from rest_framework.views import APIView

class Product_List(APIView):

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        
        return [IsAdminUser()]
    
    def get(self, request):
        queryset = Product.objects.all()
        min_price = request.query_params.get("min_price")
        if min_price:
            queryset = queryset.filter(price__gte=min_price)

        max_price = request.query_params.get("max_price")
        if max_price:
            queryset = queryset.filter(price__lt=max_price)

        json_form = Product_Serializer(queryset, many=True)
        return Response(
            json_form.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        data = request.data
        json_form = Product_Serializer(data=data)
        if json_form.is_valid():
            json_form.save()
            return Response(
                json_form.data,
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                json_form.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

class Product_Detail(APIView):

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        elif self.request.method == 'PUT':
            return [IsAdminUser()]
        
        return [IsAdminUser()]

    def get(self, request, id):
        item = get_object_or_404(Product, pk=id)
        json_form = Product_Serializer(item)
        return Response(
            json_form.data,
            status=status.HTTP_200_OK
        )

    def put(self, request, id):
        item = get_object_or_404(Product, pk=id)
        data = request.data
        json_form = Product_Serializer(data=data, instance=item)
        if json_form.is_valid():
            json_form.save()
            return Response(
                json_form.data,
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                json_form.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        

    def delete(self, request, id):
        item = get_object_or_404(Product, pk=id)
        item.delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

# 3. GenericAPIView + Mixin

from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    ListModelMixin,
    RetrieveModelMixin,
    CreateModelMixin,
    UpdateModelMixin,
    DestroyModelMixin
)

class Product_List_View(
    ListModelMixin, CreateModelMixin, GenericAPIView
):
    queryset = Product.objects.all()
    serializer_class = Product_Serializer
    
    def get(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

