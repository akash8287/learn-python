"""
URL configuration for resturant project.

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
from user import views
from user.views import customer_view
from django.urls import path


urlpatterns = [
    path('admin/', admin.site.urls),
    #path('customer_all/', views.customer_all),
    #path('create_customer/', views.create_customer),
    #path('update_customer/<int:id>/', views.update_customer),
    #path('delete_customer/<int:id>/', views.delete_customer),
    path('customer_view/', customer_view.as_view()),
    path('customer_view/<int:id>/',customer_view.as_view())
    

]
