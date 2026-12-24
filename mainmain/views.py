from django.shortcuts import render
from .models import ParkingSession

def index(request):
    sessions = ParkingSession.objects.all()
    return render(request, 'mainmain/index.html', {'sessions': sessions})