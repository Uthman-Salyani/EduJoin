from django import forms
from .models import ClassSession

class ClassSessionForm(forms.ModelForm):
    class Meta:
        model = ClassSession
        fields = ["unit", "day", "start_time", "meeting_id", "passcode", "join_link"]