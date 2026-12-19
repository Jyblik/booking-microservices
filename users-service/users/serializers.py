from rest_framework import serializers

from .models import User

class RegSer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["username", "password", "email"]

    def create(self, validated_data):
        password = validated_data.pop("password")

        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class RetUser(serializers.ModelSerializer):
    class Meta():
        model=User
        fields=["username", "email"]