from django.urls import path,include
from.views import*


urlpatterns = [
    path('',index),
    path('home/',home),
    path('employees/',employess), 
    path('employees/<int:id>/',employeedetails),
]