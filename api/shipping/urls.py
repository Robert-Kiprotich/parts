from rest_framework import routers
from django.urls import path, include
from .views import *

router = routers.DefaultRouter()
router.register("addresses", AddressViewSet)
router.register("methods", ShippingMethodViewSet)
router.register("shipments", ShipmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
