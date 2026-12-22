from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, JsonResponse
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
import json

from .models import Book
from .serializer import BookSerialize
from rest_framework import viewsets, serializers

class Booklistview(viewsets.ModelViewSet):
    model = Book
    serializer_class = BookSerialize
    queryset = Book.objects.all()

    def Book_list(request):
        book = Book.objects.all()
        response = BookSerialize(book, many = True).data
        return JsonResponse(response, json_dumps_params={'indent':4}, safe=False)

    
class loginAPI():
    def post(self,request):
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")
        is_user = User.objects.filter(username=username).first()
        if is_user:
            valid = authenticate(is_user,password)


class logoutAPI(APIView):
    def post(self,request):
        refresh_token = request.data['refresh']
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response("Logout Successfully")

    