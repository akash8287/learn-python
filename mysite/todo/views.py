from django.shortcuts import render
from django.http import JsonResponse
from django.views import View
# from django.http import request
from django.views.decorators.csrf import csrf_exempt
from rest_framework import request
from django.utils.decorators import method_decorator
from .serializers import TodoSerializer
from .models import Todo
from rest_framework.generics import ListAPIView, CreateAPIView, ListCreateAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateDestroyAPIView
import json

@method_decorator(csrf_exempt, name="dispatch")
class TodoListViewV2(RetrieveUpdateDestroyAPIView):
    model = Todo
    serializer_class = TodoSerializer
    queryset = Todo.objects.filter(name__icontains='a')




# Create your views here.
def todo_list(request):
    todos = Todo.objects.all() # return type is QuerySet
    response = TodoSerializer(todos, many=True).data
    return JsonResponse(response, json_dumps_params={'indent': 4}, safe=False)

@csrf_exempt
def create_todo(request):
    data = json.loads(request.body)
    serializer = TodoSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(serializer.data)
    return JsonResponse(serializer.errors)


def operation(request):
    if request.method == 'POST': # body, url-params
        data = json.loads(request.body)
        id = data.get('id')
        try:
            obj = Todo.objects.get(id=id)
            if obj:
                obj.delete()
            return HttpResponse(status=200)
        except Todo.DoesNotExist:
            return HttpResponse(status=404)

    if request.method == 'DELETE':
        id = request.DELETE.get('id')
        try:
            obj = Todo.objects.get(id=id)
            if obj:
                obj.delete()
            return HttpResponse(status=200)
        except Todo.DoesNotExist:
            return HttpResponse(status=404)
        
@method_decorator(csrf_exempt, name="dispatch")
class TodoView(View): # get, post, put, patch, delete
    
    def get(self, request):

        response = JsonResponse({'message': 'GET request received'}, status=200)
        response.set_cookie('test', 'test_value')
        return response

    def post(self, request):
        return JsonResponse({'message': 'POST request received'}, status=200)

    def put(self, request):
        return JsonResponse({'message': 'PUT request received'}, status=200)

    def patch(self, request):
        return JsonResponse({'message': 'PATCH request received'}, status=200)

    def delete(self, request):
        return JsonResponse({'message': 'DELETE request received'}, status=200)

class AuthenticationView(View):

    def login(self, request):
        
        return JsonResponse({'message': 'LOGIN request received'}, status=200)