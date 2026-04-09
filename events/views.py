from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event, EventRegistration
from partners.models import Partner


def home_view(request):
    all_events = Event.objects.filter(status='upcoming')[:8]
    partners = Partner.objects.filter(is_active=True)
    return render(request, 'home.html', {
        'all_events': all_events,
        'partners': partners,
    })


def events_view(request):
    status = request.GET.get('status', '')
    events = Event.objects.all()
    if status:
        events = events.filter(status=status)
    return render(request, 'events/list.html', {'events': events, 'current_status': status})


def event_detail_view(request, pk):
    event = get_object_or_404(Event, pk=pk)
    user_application = None
    if request.user.is_authenticated:
        from applications.models import Application
        user_application = Application.objects.filter(user=request.user, event=event).first()
    return render(request, 'events/detail.html', {
        'event': event,
        'user_application': user_application,
    })


@login_required
def register_for_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if event.spots_left <= 0:
        messages.error(request, 'Sorry, this event is full.')
        return redirect('event_detail', pk=pk)
    reg, created = EventRegistration.objects.get_or_create(user=request.user, event=event)
    if created:
        messages.success(request, f'Successfully registered for {event.title}!')
    else:
        messages.info(request, 'You are already registered for this event.')
    return redirect('my_events')


@login_required
def unregister_from_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    EventRegistration.objects.filter(user=request.user, event=event).delete()
    messages.success(request, f'Unregistered from {event.title}.')
    return redirect('my_events')
