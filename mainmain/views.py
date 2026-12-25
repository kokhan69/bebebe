from django.shortcuts import render
from .models import ParkingSession

def index(request):
    sessions = ParkingSession.objects.all()
    return render(request, 'mainmain/index.html', {'sessions': sessions})

def search(request):
    search_query = request.GET.get('search', '')

    if search_query:
        sessions = ParkingSession.objects.filter(car__license_plate_number__icontains=search_query)
    else:
        sessions = ParkingSession.objects.all()

    return render(request, 'mainmain/notes_on_the_campsite.html', {'sessions': sessions, 'search_query': search_query})