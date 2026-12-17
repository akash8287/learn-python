from django.shortcuts import render
from django.http import request, HttpResponse
from .models import Customer_details
from django.http import JsonResponse, response
import json,http
from django.views import View

class customer_view(View):
    def get(self, request,id=None):
        #id = request.query_params.get('id', None)
        if id is not None:
             try:
                  customerInformation = Customer_details.objects.get(id=id)
             except Customer_details.DoesNotExist:
                  return JsonResponse ({"not found"})
             return JsonResponse ({
                  
                  'name'    : customerInformation.name,
                  'address' : customerInformation.text,
                  'age'     : customerInformation.age,
                   'id'     : customerInformation.id
             })
        
        
        return JsonResponse("data available",safe=False)

    def post(self, request):
            try:
                 data = json.loads(request.body)
            except json.detect_encoding:
                 return JsonResponse("error")     
            
            name    = data.POST.get('name')
            address = data.POST.get('address')
            age     = data.POST.get('age')
            
            if 'name' and 'address' and 'age':
                 Customer_details.objects.create(
                      name    =   name,
                      address =   address,
                      age     =   age,                      
            )
            return JsonResponse({"message": "create user"})
    
    def put(self, request, id):
         cust_info      = Customer_details.objects.get(id=id)
         cust_info.name = request.get('name', cust_info.name)
         cust_info.text = request.get('address', cust_info.text)
         cust_info.age  = request.get('age', cust_info.age)
         cust_info.save()
         return JsonResponse({"message": "delete user"})
    
    def delete(self, request, id):
         cust_info      = Customer_details.objects.get(id=id)
         if cust_info:
             cust_info.delete()
             return HttpResponse("deleted")
         else:
              return HttpResponse("not found")








# # def customer_all(request):
# #     customerInformation=Customer_details.objects.all()

# #     result=[]
# #     for cu in customerInformation:
# #         result.append({
# #             'name':cu.name,
# #             'address':cu.text,
# #             'age':cu.age,
# #             'id':cu.id
# #         })

# #     return JsonResponse(json.dumps(result), safe=False)


# def create_customer(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         address= request.POST.get("address")
#         age = request.POST.get('age')

#         if name and address and age:   
#             Customer_details.objects.create(
#             name=name,
#             address=address,
#             age=age
#         )
#     return HttpResponse("success")

# def update_customer(request, id):
#     if request.method == 'PUT':
#         cust_info=Customer_details.objects.get(id=id)
#         cust_info.name = request.get('name', cust_info.name)
#         cust_info.text = request.get('address', cust_info.text)
#         cust_info.age  = request.get('age', cust_info.age)
#         cust_info.save()
#     return HttpResponse("updated")

# def delete_customer(request, id=id):
#     cust_info = Customer_details.objects.get(id=id)
#     if cust_info:
#         cust_info.delete()
#         return HttpResponse("deleted")
#     else:
#         return HttpResponse("not found")
