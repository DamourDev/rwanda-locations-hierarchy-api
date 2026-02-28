from django.urls import path, include
from rest_framework import routers
from .views import (
    ProvinceViewSet, DistrictViewset,
    SectorViewSet, CellViewSet, VillageViewSet
)

from . import views

# Create a router and register our viewsets
router = routers.DefaultRouter()
router.register(r'provinces', ProvinceViewSet)
router.register(r'districts', DistrictViewset)
router.register(r'sectors', SectorViewSet)
router.register(r'cells', CellViewSet)
router.register(r'villages', VillageViewSet)



urlpatterns = [
    path('', include(router.urls)),
]