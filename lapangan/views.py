from django.shortcuts import render
from rest_framework import viewsets
from .models import JenisLapangan, Lapangan, Booking
from .serializers import JenisLapanganSerializer, LapanganSerializer, BookingSerializer

class JenisLapanganViewSet(viewsets.ModelViewSet):
    queryset = JenisLapangan.objects.all()
    serializer_class = JenisLapanganSerializer

class LapanganViewSet(viewsets.ModelViewSet):
    queryset = Lapangan.objects.all()
    serializer_class = LapanganSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer