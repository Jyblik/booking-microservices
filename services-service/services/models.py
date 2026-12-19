import uuid
from django.db import models

class Service(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False,)
    user_id = models.UUIDField()
    
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2,)
    currency = models.CharField(max_length=3)
    
    duration = models.DurationField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()


    def save(self, *args, **kwargs):
        self.end_time = self.start_time + self.duration
        super().save(*args, **kwargs)