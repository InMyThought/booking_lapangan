from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JenisLapanganViewSet, LapanganViewSet, BookingViewSet

# Membuat Router
router = DefaultRouter()
router.register(r'jenis-lapangan', JenisLapanganViewSet)
router.register(r'lapangan', LapanganViewSet)
router.register(r'booking', BookingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]