from django.db import models
from django.conf import settings

class Event(models.Model):
    title=models.TextField()
    description=models.TextField()
    date=models.DateTimeField()
    total_seats=models.PositiveIntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    

class Registration(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='registrations'
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='registrations'
    )
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'event')