import uuid
from django.db import models

class Booking(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False,)
    user_id = models.UUIDField()
    service_id = models.UUIDField()

    name = models.CharField(max_length=100)

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()