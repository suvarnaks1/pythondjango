from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def members(request):
    return HttpResponse("hello world")

def uipage(request):
    movie_details={
        "title":"Allu Movie",
        "Moviename":" Bunny",
        "Year":2002,
        'sucess':True
    }

    movie_list = {
    "movies": [
        {"titles": "Allu Movie", "Movienames": "Bunny", "Years": 2022, "success": True},
        {"titles": "Another Movie", "Movienames": "Ram", "Years": 2010, "success": False},
        {"titles": "New Hit", "Movienames": "Sai", "Years": 2025, "success": True}
    ]
}

    return render(request,'hello.html',movie_list)