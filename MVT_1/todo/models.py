from django.db import models

# Create your models here.
class movies(models.Model):
    aboutmovie = models.CharField(max_length=100)
    movie_name = models.CharField(max_length=100)
    director_name = models.CharField(max_length=50)
    publication_date = models.DateField()

   