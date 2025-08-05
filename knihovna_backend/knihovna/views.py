from rest_framework import viewsets
from .models import Autor, Kniha, Pobocka
from .serializers import AutorSerializer, KnihaSerializer, PobockaSerializer

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer

class KnihaViewSet(viewsets.ModelViewSet):
    queryset = Kniha.objects.all()
    serializer_class = KnihaSerializer

class PobockaViewSet(viewsets.ModelViewSet):
    queryset = Pobocka.objects.all()
    serializer_class = PobockaSerializer