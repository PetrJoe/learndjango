from django.shortcuts import render,redirect, get_object_or_404
from .models import *

def index(request):
    return render(request, 'index.html')


def todo(request):
    todos = Todo.objects.all()
    context = {
        'todos': todos
    }
    return render(request, 'todo.html', context)


def gettodo(request):
    todo_id = request.GET.get('id')
    todo = get_object_or_404(Todo, id=todo_id)
    context = {
        'todo': todo
    }
    return render(request, 'todo_detail.html', context)


def create_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        Todo.objects.create(title=title, description=description)
        return redirect('todo')
    return render(request, 'create_todo.html')


def update_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.title = request.POST.get('title')
        todo.description = request.POST.get('description')
        todo.save()
        return redirect('todo')
    context = {
        'todo': todo
    }
    return render(request, 'update_todo.html', context)


def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.delete()
        return redirect('todo')
    context = {
        'todo': todo
    }
    return render(request, 'delete_todo.html', context) 