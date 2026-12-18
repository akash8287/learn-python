import json

from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response

class LoginAPIView():

    def post(self, request):
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")

        is_user = User.objects.filter(username=username).first()
        if is_user:
            valid = authenticate(is_user, password)


class LogoutAPIView(APIView):

    def post(self,request):
        refresh_token = request.data['refresh']
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response("logout succesfully")

        
    
