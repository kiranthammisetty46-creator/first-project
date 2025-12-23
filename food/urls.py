from django.urls import path
from food.views import *
from templates import *
urlpatterns=[
    path('food/',food,name='food'),
]