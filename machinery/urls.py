from django.urls import path
from . import views

app_name = 'machinery'

urlpatterns = [
    path('', views.machinery_list, name='list'),
]