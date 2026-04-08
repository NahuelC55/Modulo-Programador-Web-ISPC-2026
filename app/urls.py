from django.contrib import admin
from django.urls import path, include
from django.urls import path
from .views import UserView, RoleView, lista_usuarios_html # Agregamos la nueva función


urlpatterns = [
    path('users', UserView.as_view()),
    path('roles', RoleView.as_view()),
    # Nueva ruta para el HTML
    path('web/users/', lista_usuarios_html, name='user_list_web'),
]