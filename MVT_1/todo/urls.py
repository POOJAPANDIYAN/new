from django.urls import path
from . import views

urlpatterns = [
    path('movies_list/', views.movies_list, name='movies_list'),  # Ensure the correct URL pattern
    # ... other URL patterns if present
]
