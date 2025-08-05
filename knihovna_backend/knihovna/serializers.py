from rest_framework import serializers
from .models import Autor, Kniha, Pobocka


class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'


class PobockaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pobocka
        fields = '__all__'


class KnihaSerializer(serializers.ModelSerializer):
    autoři_detail = AutorSerializer(source='autori', many=True, read_only=True)
    pobocka_detail = PobockaSerializer(source='pobocka', read_only=True)

    class Meta:
        model = Kniha
        fields = '__all__'