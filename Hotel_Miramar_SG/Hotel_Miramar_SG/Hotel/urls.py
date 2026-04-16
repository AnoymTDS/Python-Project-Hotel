from django.urls import path

from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('rooms/', views.rooms, name = 'rooms'),
    path('standard-room/', views.standard_rooms, name ='standard-room'),


]