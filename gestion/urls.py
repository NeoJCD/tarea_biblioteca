from django.urls import path
from .views import ListaLibros

urlpatterns = [
    # as_view() es un método de POO que convierte la clase en una vista web
    path('', ListaLibros.as_view(), name='inicio'), 
]