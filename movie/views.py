from django.shortcuts import render
from django.http import JsonResponse
from django.http import request
from .models import Movie
import json
from django.views.decorators.csrf import csrf_exempt

def all_info(request):
    movie = Movie.objects.all()
    print(movie)
    response = []
    for i in movie:
        response.append({
            'name': i.name,
            'text': i.text,
        })
    return JsonResponse(response,json_dumps_params ={'indent':2},  safe=False)

def get_info(request,id):
    movie = Movie.objects.get(id=id)
    print(movie)

    response = {
        'id': movie.id,
        'name': movie.name,
        'text': movie.text,
    }
    return JsonResponse(response,json_dumps_params ={'indent':2},  safe=False)

@csrf_exempt
def create(request):
    if request.method == "POST":
        # Retrieve data using the input's 'name' attribute
        # username = request.POST.get("username")
        name = request.POST.get("name")
        text = request.POST.get("text")

        movie = Movie.objects.create(
            name=name,
            text=text,
        )
        # Save data to the database if provided

        return JsonResponse({
            "message": "Movie created successfully",
            "id": movie.id
        })

    return JsonResponse({"message": "Only POST request allowed"})
    #     if username:
    #         user = Movie.objects.create(name=username)


@csrf_exempt
def update(request, id):
    if request.method == "POST":

        movie = Movie.objects.get(id=id)

        movie.name = request.POST.get("name")
        movie.text = request.POST.get("text")

        movie.save()

        return JsonResponse({
            "message": "Movie updated successfully"
        })

    return JsonResponse({"message": "Only POST request allowed"})

@csrf_exempt
def delete(request, id):
    if request.method == "POST":
        movie = Movie.objects.get(id=id)

        movie.delete()

        return JsonResponse({
            "message": "Movie deleted successfully"
        })
    
    return JsonResponse({"message": "Only POST request allowed"})