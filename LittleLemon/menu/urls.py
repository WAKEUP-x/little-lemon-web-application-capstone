from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_list, name='menu_list'),
    path('menu_item/<int:item_id>/', views.menu_item_detail, name='menu_item_detail'),
]
