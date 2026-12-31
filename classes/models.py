from django.db import models

# Create your models here.
class ClassSession(models.Model):
    unit = models.CharField(max_length=100)
    day = models.CharField(max_length=10)
    start_time = models.TimeField()
    meeting_id = models.CharField(max_length=100)
    passcode = models.CharField(max_length=100)

    def __str__(self):
        return f"Unit: {self.unit}. Day: {self.day}. Start Time: {self.start_time}. Meeting ID:{self.meeting_id}"
