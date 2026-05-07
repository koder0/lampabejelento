from rest_framework import serializers
from .models import Varos, Utca, Bejelentes

class VarosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Varos
        fields = '__all__'

class UtcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Utca
        fields = '__all__'
        depth = 1

class BejelentesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bejelentes
        fields = '__all__'
        depth = 2