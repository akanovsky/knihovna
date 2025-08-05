from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'autori', views.AutorViewSet)
router.register(r'knihy', views.KnihaViewSet)
router.register(r'pobočky', views.PobockaViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]