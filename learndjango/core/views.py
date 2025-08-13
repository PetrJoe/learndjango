from django.shortcuts import render
from .models import *

def index(request):
    return render(request, 'index.html')


def todo(request):
    todos = Todo.objects.all()
    context = {
        'todos': todos
    }
    return render(request, 'todo.html', context)


