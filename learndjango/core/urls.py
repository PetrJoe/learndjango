
from django.urls import path
from .views import *


urlpatterns = [
    path('', index, name='index'),
    path('todo/', todo, name='todo'),
]
