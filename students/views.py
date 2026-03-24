from django.shortcuts import render
from .models import student

def home(request):
    students=student.object.all()
    return render(request,'home.html',{'students':students})

# Create your views here.
