
from django.urls import path
from .views import *


urlpatterns = [
    path('', index, name='index'),
    path('todo/', todo, name='todo'),
    path('todo/<int:todo_id>/', gettodo, name='gettodo'),
    path('todo/create/', create_todo, name='create_todo'),
    path('todo/update/<int:todo_id>/', update_todo, name='update_todo'),
    path('todo/delete/<int:todo_id>/', delete_todo, name='delete_todo'),    
]
