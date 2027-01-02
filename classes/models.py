from django.db import models

# Create your models here.
DAYS = [
    (1, "Monday"),
    (2, "Tuesday"),
    (3, "Wednesday"),
    (4, "Thursday"),
    (5, "Friday"),
    (6, "Saturday"),
    (7, "Sunday")
]
class ClassSession(models.Model):
    unit = models.CharField(max_length=100)
    day = models.IntegerField(choices=DAYS)
    start_time = models.TimeField()
    meeting_id = models.CharField(max_length=100)
    passcode = models.CharField(max_length=100)
    join_link = models.URLField(blank=True)

    def __str__(self):
        return f"Unit: {self.unit}. Day: {self.get_day_display()}. Start Time: {self.start_time}. Meeting ID:{self.meeting_id}"
