from django.shortcuts import render
from django.http import Http404, JsonResponse # Para el endpoint info y manejo de errores
from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.exceptions import NotFound # Para lanzar error 404 limpio
from rest_framework.permissions import IsAuthenticated, DjangoModelPermissions

# Importamos nuestros modelos y serializers
from .models import Departamento, Usuario, Sensor, Historial
from .serializers import (
    DepartamentoSerializer, 
    UsuarioSerializer, 
    SensorSerializer, 
    HistorialSerializer
)

def info_view(request):
    data = {
        "proyecto": "SmartConnect IoT",
        "version": "1.0",
        "autor": "Carlos",
        "asignatura": "Programación Back End",
        "descripcion": "API RESTful para gestión de sensores IoT y control de acceso."
    }
    return JsonResponse(data)

class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, DjangoModelPermissions] 

    def get_object(self):
        try:
            return super().get_object()
        except Http404:
            raise NotFound("El recurso solicitado no existe o no fue encontrado.")

class DepartamentoViewSet(BaseViewSet):
    queryset = Departamento.objects.all()
    serializer_class = DepartamentoSerializer

class UsuarioViewSet(BaseViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class SensorViewSet(BaseViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

class HistorialViewSet(BaseViewSet):
    queryset = Historial.objects.all()
    serializer_class = HistorialSerializer