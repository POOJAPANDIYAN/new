from django.shortcuts import render

# Create your views here.
from .models import movies

def movies_list(request):
   movie = movies.objects.all()
   return render(request, 'movies.html', {'movie': movie})
