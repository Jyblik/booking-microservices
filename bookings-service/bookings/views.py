from rest_framework.generics import (ListAPIView, CreateAPIView, DestroyAPIView)
from rest_framework.permissions import IsAuthenticated

from .models import Booking
from .serializers import (BookSer, BookingRetr)
from .booking_service import create_booking

class BookCDView(CreateAPIView):
    queryset=Booking.objects.all()
    serializer_class=BookSer
    permission_classes=[IsAuthenticated]

    def perform_create(self, serializer):
        user_id = self.request.user.id
        service_id = serializer.validated_data["service_id"]
        start_time = serializer.validated_data["start_time"]
        end_time = serializer.validated_data["end_time"]
        booking = create_booking(user_id, service_id, start_time, end_time)
        serializer.instance = booking

class BookDestroy(DestroyAPIView):
    queryset=Booking.objects.all()

class BookRetrieve(ListAPIView):
    queryset=Booking.objects.all()
    serializer_class=BookingRetr
    permission_classes=[IsAuthenticated]