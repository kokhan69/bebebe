from django import forms
from .models import ParkingSession, Car

class ParkingSessionForm(forms.ModelForm):
    class Meta:
        model = ParkingSession
        fields = ['car']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['car'].queryset = Car.objects.filter(owner=user)