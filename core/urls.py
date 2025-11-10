from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path("chatting/<room_name>/",views.chatting,name="chatting")
]
