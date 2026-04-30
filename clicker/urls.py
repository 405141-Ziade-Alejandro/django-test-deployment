from django.urls import path
from . import views

urlpatterns = [
    # Esto hace que el contador sea la página de inicio de la app
    path('', views.index, name='index'),
]