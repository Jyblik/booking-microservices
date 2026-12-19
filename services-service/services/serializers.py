from rest_framework import serializers

from .models import Service

class ServSer(serializers.ModelSerializer):
    class Meta:
        model=Service
        fields=["id", "name", "description", "price", "currency", "duration", "start_time", "end_time"]
        read_only_fields=["id", "end_time"]

class ServAval(serializers.ModelSerializer):
    class Meta:
        model=Service
        fields=["name", "start_time", "end_time"]