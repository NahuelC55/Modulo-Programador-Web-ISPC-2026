from rest_framework.response import Response
from rest_framework.views import APIView as ApiView
from app.models import User, Role
from app.serializers import UserSerializer, RoleSerializer
from django.shortcuts import render # Importación requerida 
from .models import User


class UserView(ApiView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = 201)
        return Response(serializer.errors, status = 400)

class RoleView(ApiView):
    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = 201)
        return Response(serializer.errors, status = 400)
    


def lista_usuarios_html(request):
    usuarios_db = User.objects.all() # Aquí los traés de la DB
    # El nombre a la IZQUIERDA de los ':' es el que uso en mi template, o sea usuarios
    return render(request, 'app/user_list.html', {'usuarios': usuarios_db})