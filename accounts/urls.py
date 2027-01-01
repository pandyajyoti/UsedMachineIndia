from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/buyer/', views.register_buyer, name='register_buyer'),
    path('register/seller/', views.register_seller, name='register_seller'),
]