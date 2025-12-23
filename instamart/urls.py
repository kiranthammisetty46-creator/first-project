from django.urls import path
from food.views import *
from instamart.views import *
from templates import *
urlpatterns=[
    path('instamart/',instamart,name='instamart'),
]