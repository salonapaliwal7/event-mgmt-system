from django.db import models
from django.utils.timezone import now
from pytz import timezone

IST = timezone('Asia/Kolkata')

class Event(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    max_capacity = models.PositiveIntegerField()

# override django's default save to store times of any timezone in IST
    def save(self, *args, **kwargs):
        self.start_time = self.start_time.astimezone(IST)
        self.end_time = self.end_time.astimezone(IST)
        super().save(*args, **kwargs)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['name', 'location', 'start_time', 'end_time'], name='unique_event')
        ]        


class Attendee(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='attendees')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['email', 'event'], name='unique_attendee_per_event')
        ]
