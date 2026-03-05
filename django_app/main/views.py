from django.shortcuts import render
from .models import Message

def home(request):
    return render(request, "main/home.html")

def greet(request, name):
    return render(request, "main/greet.html", {"name": name})

def messages_view(request):
    all_msgs = Message.objects.all()
    return render(request, "main/messages.html", {"messages": all_msgs})