from django.shortcuts import render
from django.http import HttpResponse
from .models import ClassSession
from .forms import ClassSessionForm
# Create your views here.

def home(request):
    sessions = ClassSession.objects.order_by("day", "start_time")
    return render(request, "classes/home.html", {"sessions": sessions})

def add_class_session(request):
    class_session_form = ClassSessionForm()
    return render(request, "classes/add_class_session.html", {"class_session_form": class_session_form})