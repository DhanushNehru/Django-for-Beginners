from django.shortcuts import render
from .models import TodoItem

def home(request):
    todos = TodoItem.objects.all()
    return render(request, "home.html", {"todos": todos})
