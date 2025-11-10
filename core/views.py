from django.shortcuts import render

# Create your views here.
def chatting(request,room_name):
    return render(request,"chatting.html",{"room_name":room_name})