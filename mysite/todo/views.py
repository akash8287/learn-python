from django.shortcuts import render
from django.http import JsonResponse
from django.http import request
from .models import Todo
import json

# Create your views here.
def todo_list(request):
    todos = Todo.objects.all() # return type is QuerySet
    print(todos)
    response = []
    for todo in todos:
        response.append(
            {
                'name': todo.name,
                'text': todo.text,
            }
        )
    return JsonResponse(response, json_dumps_params={'indent': 4}, safe=False)