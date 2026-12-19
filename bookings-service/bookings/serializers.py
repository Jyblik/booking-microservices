from rest_framework import serializers

from .models import Booking

class BookSer(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields=["service_id", "start_time", "end_time"]

class BookingRetr(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields=["id", "name", "service_id", "start_time", "end_time"]