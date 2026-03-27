from django.views.generic import ListView
from .models import Libro

class ListaLibros(ListView):
    # Aplicando herencia de POO con ListView
    model = Libro
    template_name = 'gestion/lista_libros.html'
    context_object_name = 'libros'