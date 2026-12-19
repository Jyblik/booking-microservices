import logging
from django.db import transaction
from django.conf import settings

from datetime import datetime
from .models import Booking

from .service_client import (get_service_details, get_user_email)
from .email_service import (create_email, send_email)

@transaction.atomic
def create_booking(user_id, service_id, booking_start, booking_end):
    data = get_service_details(service_id)

    service_start = datetime.fromisoformat(data["start_time"])
    service_end = datetime.fromisoformat(data["end_time"])

    if booking_start >= booking_end:
        raise ValueError("Invalid time")
    
    if booking_start < service_start or booking_end > service_end:
        raise ValueError("Current Time is unavailible")
    
    check_overlap(service_id, booking_start, booking_end)

    booking = Booking.objects.create(user_id=user_id, 
                                     service_id=service_id, 
                                     name=data["name"], 
                                     start_time=booking_start,
                                     end_time=booking_end)
    transaction.on_commit(
        lambda: send_booking_email(
            user_id,
            {
                "user_id": user_id,
                "service_id": service_id,
                "start_time": booking_start,
                "end_time": booking_end,
            },
        )
    )
    return booking

def check_overlap(service_id, start_time, end_time):
    overlap = Booking.objects.filter(
        service_id=service_id,
        start_time__lt=end_time,
        end_time__gt=start_time
    ).exists()

    if overlap:
        raise ValueError("Overlap")
    

def send_booking_email(user_id, body):
    recipient = get_user_email(user_id)

    message = create_email(settings.DEFAULT_FROM_EMAIL, recipient["email"], "Booking Information", body,)
    result = send_email(message)
    if result:
        logging.warning("Rejected recipients: %s", result)
    else:
        logging.info("Email successfully sent")