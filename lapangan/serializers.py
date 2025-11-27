from rest_framework import serializers
from .models import JenisLapangan, Lapangan, Booking

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

class LapanganSerializer(serializers.ModelSerializer):
    # Opsional: Jika ingin melihat data booking saat mengambil detail lapangan
    # booking_list = BookingSerializer(many=True, read_only=True)
    
    class Meta:
        model = Lapangan
        fields = '__all__'

class JenisLapanganSerializer(serializers.ModelSerializer):
    class Meta:
        model = JenisLapangan
        fields = '__all__'