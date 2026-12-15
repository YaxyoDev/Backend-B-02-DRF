from django.urls import path
# from .views import product_list_api, product_detail_api, product_create_api
# from .views import Product_List, Product_Detail
from .views import Product_List_View

urlpatterns = [
#     path('products/', product_list_api),
#     path('products/<int:id>/', product_detail_api),
#     path('create/', product_create_api),

    # path('products/', Product_List.as_view()),
    # path('products/<int:id>/', Product_Detail.as_view()),

    path('products/', Product_List_View.as_view())
]

