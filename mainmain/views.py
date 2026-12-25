from django.shortcuts import render, redirect
from .models import ParkingSession
from django.contrib.auth.decorators import login_required
from .forms import ParkingSessionForm
from django.core.paginator import Paginator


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


@login_required
def profile(request):
    if request.method == 'POST':
        form = ParkingSessionForm(request.POST, user=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ParkingSessionForm(user=request.user)

    user_sessions = ParkingSession.objects.filter(car__owner=request.user).order_by('-entry_time')

    paginator = Paginator(user_sessions, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'mainmain/profile.html', {'form': form, 'page_obj': page_obj})
