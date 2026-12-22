from django.shortcuts import render
from django.contrib.auth import authenticate, logout
import json
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from rest_framework.views import APIView,View
from django.http import HttpRequest, HttpResponse, JsonResponse, response
# Create your views here.

class LoginAPIView(APIView):

    def login(self, request):
        data = json.loads(request.body)

        username = data.get("username")
        password = data.get("password")
        is_user  = User.objects.filter(username=username).first()

        if is_user:
            valid = authenticate(is_user, password)
            if valid:
                print(True)
        return HttpResponse("login success!")

class LogoutAPIView(APIView):

    def post(self, request):
        token = RefreshToken(request.data.get[token])
        token.blacklist()    
        return response({
            "msg": "logout successful"
        })










    # def post(self, request, id):
    #     name    = request.data.get('name')
    #     address = request.data.get('address')
    #     branch  = request.data.get('branch')

    #     if name and address and branch:
    #         Student_Information.objects.create(
    #             name    =   name,
    #             address =   address,
    #             branch  =   branch
    #         )
    #         return response({"create user: success !"})

    # def get(self, request, id=None):

    #     if id is not None:
    #         try:
                
    #             Student_Information.objects.get(id=id)
            
    #         except Student_Information.DoesNotExist:
                
    #             return JsonResponse({'msg':'user not found'}, safe=False)
    #         return JsonResponse({
    #             'name'      :   Student_Information.name,
    #             'address'   :   Student_Information.address,
    #             'branch'    :   Student_Information.branch
    #         })
    #     return JsonResponse({"Data available"}, safe=False)
    
    # def put(self, request, id):

    #     student_details         = Student_Information.objects.get(id=id)
    #     student_details.name    = request.get('name', student_details.name)
    #     student_details.address = request.get('address', student_details.address)
    #     student_details.save()
    #     return JsonResponse({"message": "delete user"})

    # def delete(self, request, id):
        
    #     student_data =Student_Information.objects.get(id=id)
    #     if student_data:
    #         student_data.delete()
    #         student_data.save()
    #         return HttpResponse("user deleted succesfully")