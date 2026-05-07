from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Varos, Utca, Bejelentes
from .serializers import VarosSerializer, UtcaSerializer, BejelentesSerializer

# Create your views here.
@api_view(['GET'])
def varosok(request):
    if request.method == 'GET':
        varosok = Varos.objects.all().order_by('varosNev')
        serializer = VarosSerializer(varosok, many=True)
        return Response(serializer.data)
    
@api_view(['GET'])
def utcak(request, _varosNev):
        keresettVaros = Varos.objects.get(varosNev=_varosNev)
        utcak = Utca.objects.filter(varos=keresettVaros)
        serializer = UtcaSerializer(utcak, many=True)
        return Response(serializer.data)

@api_view(['GET'])
def bejelentesek(request):
    if request.method == 'GET':
        bejelentesek = Bejelentes.objects.all().order_by('-idopont')
        serializer = BejelentesSerializer(bejelentesek, many=True)
        return Response(serializer.data)  