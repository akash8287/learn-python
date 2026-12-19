from django.shortcuts import render
from django.contrib.auth.models import User
import json
from django.contrib.auth import logout
from rest_framework.views import APIView
from django.http import HttpResponse
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


# Create your views here.
class LoginAPIView(APIView):

    def login(self, request):
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")

        is_user = User.objects.filter(username=username).first()
        if is_user:
            valid = authenticate(is_user, password)
            if valid:
                print(True)
        return HttpResponse("login success")


class LogoutView(APIView):
    def post(self, request):
        token = RefreshToken(request.data["refresh"])
        token.blacklist()
  
  