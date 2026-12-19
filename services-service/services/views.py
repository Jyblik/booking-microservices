from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Service
from .serializers import (ServSer, ServAval)

class ServVeiw(ModelViewSet):
    queryset=Service.objects.all()
    serializer_class=ServSer

    def get_permissions(self):
        if self.action == "aval":
            return []
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)

    @action(detail=True, methods=["get"], url_path="aval")
    def aval(self, request, pk=None):
        service = self.get_object()
        serializer = ServAval(service)
        return Response(serializer.data)