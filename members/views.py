from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def members(request):
    return HttpResponse("hello world")

def uipage(request):
    movie_details={
        "title":"Allu Movie",
        "Moviename":" Bunny",
        "Year": "1222"
    }
    return render(request,'hello.html',movie_details)