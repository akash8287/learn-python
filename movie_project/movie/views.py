from django.shortcuts import render
from django.http import JsonResponse
from .models import Movie
import json
from django.views.decorators.csrf import csrf_exempt

from django.views import View
from django.utils.decorators import method_decorator
from .serializers import MovieSerializer
from rest_framework import viewsets, serializers
from rest_framework.generics import ListAPIView, CreateAPIView, ListCreateAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateDestroyAPIView

@method_decorator(csrf_exempt, name="dispatch")
class MovieListView(viewsets.ModelViewSet):
    model = Movie
    serializer_class = MovieSerializer
    queryset = Movie.objects.all()
    # queryset = Movie.objects.filter(name__icontains='a')
    

    # Create your views here.
    def Movie_list(request):
        movie = Movie.objects.all() # return type is QuerySet
        response = MovieSerializer(movie, many=True).data
        return JsonResponse(response, json_dumps_params={'indent': 4}, safe=False)

@method_decorator(csrf_exempt, name='dispatch')
class MovieView(View):

    def get(self,request,id=None):
        movie_id = id or request.GET.get('id')
        try:
            if id is not None:
                movie = Movie.objects.get(id=id)
                response = {
                    "id": movie.id,
                    "name": movie.name,
                    "text": movie.text
                }
                return JsonResponse(response, safe=False)
            else:
                movie = Movie.objects.all()
                print(movie)
                response = []
                for i in movie:
                    response.append({
                        "id": i.id,
                        'name': i.name,
                        'text': i.text,
                    })
                return JsonResponse(response,safe=False)
            
        except Exception as e:
            return JsonResponse({'error': 'Error'})

    def post(self,request):
        try:
            data = json.loads(request.body)
            name = data.get("name")
            text = data.get("text")
            movie = Movie.objects.create(name = name , text = text)
            return JsonResponse({"message": "successfully created", "id": movie.id})

        except Exception as e:
            return JsonResponse({"error": "error"})

    def put(self,request,id):
        try:
            movie = Movie.objects.get(id = id)
            data = json.loads(request.body)
            print(data)
            movie.name = data.get("name", movie.name)
            movie.text = data.get("text", movie.text)
            movie.save()
            return JsonResponse({"message": "successfully updated"})
        
        except Exception as e:
            return JsonResponse({"error": "error"})

    def delete(self,request,id):
        try:
            movie = Movie.objects.get(id = id)
            movie.delete()
            return JsonResponse({"message": "successfully deleted"})
        
        except Exception as e:
            return JsonResponse({"error": "error"})


# def all_info(request):
#     movie = Movie.objects.all()
#     print(movie)
#     response = []
#     for i in movie:
#         response.append({
#             'name': i.name,
#             'text': i.text,
#         })
#     return JsonResponse(response,json_dumps_params ={'indent':2},  safe=False)
    
# def get_info(request,id):
#     movie = Movie.objects.get(id=id)
#     print(movie)

#     response = {
#         'id': movie.id,
#         'name': movie.name,
#         'text': movie.text,
#     }
#     return JsonResponse(response,json_dumps_params ={'indent':2},  safe=False)

# @csrf_exempt
# def create(request):
#     if request.method == "POST":
#         # Retrieve data using the input's 'name' attribute
#         # username = request.POST.get("username")
#         name = request.POST.get("name")
#         text = request.POST.get("text")

#         movie = Movie.objects.create(
#             name=name,
#             text=text,
#         )
#         # Save data to the database if provided

#         return JsonResponse({
#             "message": "Movie created successfully",
#             "id": movie.id
#         })

#     return JsonResponse({"message": "Only POST request allowed"})
#     #     if username:
#     #         user = Movie.objects.create(name=username)


# @csrf_exempt
# def update(request, id):
#     if request.method == "POST":

#         movie = Movie.objects.get(id=id)

#         movie.name = request.POST.get("name")
#         movie.text = request.POST.get("text")

#         movie.save()

#         return JsonResponse({
#             "message": "Movie updated successfully"
#         })

#     return JsonResponse({"message": "Only POST request allowed"})

# @csrf_exempt
# def delete(request, id):
#     if request.method == "POST":
#         movie = Movie.objects.get(id=id)

#         movie.delete()

#         return JsonResponse({
#             "message": "Movie deleted successfully"
#         })
    
#     return JsonResponse({"message": "Only POST request allowed"})