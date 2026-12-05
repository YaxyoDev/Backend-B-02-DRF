from django.urls import path
from .views import (
    get_status, 
    contact_api, 
    food_list_api, 
    food_detail_api, 
    food_list_bycategory,
    create_food_api,
    update_food_api
)

urlpatterns = [
    path('get-status/', get_status),
    path('contact/', contact_api),

    path('food-list/', food_list_api),
    path('food-detail/<int:id>/', food_detail_api),
    path('update-food/<int:id>/', update_food_api),
    path('create-food/', create_food_api)
    # path('food-list/<int:category>/', food_list_bycategory),
]
