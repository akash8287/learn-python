"""
URL configuration for mymovie project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from movie import views

    
# urlpatterns = [
#     path('admintest/', admin.site.urls),
#     path('movie_view/',views.MovieView),
#     ]

# urlpatterns = [
#     path('admintest/', admin.site.urls),
#     path('movie/', views.all_info)]
#     path('movie_get/<int:id>/', views.get_info),
#     path('movie_create/', views.create),
#     path('movie_update/<int:id>/', views.update),
#     path('movie_delete/<int:id>/',views.delete),
# ]


from movie.views import MovieView, MovieListView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('movies/', MovieView.as_view()),
    path('movies/<int:id>/', MovieView.as_view()),
    # path("api-auth/", include("rest_framework.urls")),
    # path('movies_s/', views.MovieListView.as_view()),
    # path('movies_s/<int:pk>/', views.MovieListView.as_view()),
    path('movies_s/', views.MovieListView.as_view({'get': 'list','post': 'create'})),
    path('movies_s/<int:pk>/', views.MovieListView.as_view({'get': 'retrieve','put': 'update','delete': 'destroy'})),

]
#    path('todos_v2/', views.TodoView.as_view())
#    path('todos_v3/<int:pk>/', views.TodoListViewV2.as_view()),