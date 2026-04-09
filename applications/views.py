from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Application
from .forms import ApplicationForm
from events.models import Event


@login_required
def apply_view(request, event_pk):
    event = get_object_or_404(Event, pk=event_pk)

    existing = Application.objects.filter(user=request.user, event=event).first()
    if existing:
        messages.info(request, 'You have already submitted an application for this event.')
        return redirect('my_applications')

    if event.status != 'upcoming':
        messages.error(request, 'Applications are closed for this event.')
        return redirect('event_detail', pk=event_pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user  = request.user
            application.event = event
            application.save()
            messages.success(request, f'Your application for "{event.title}" has been submitted! We will review it shortly.')
            return redirect('my_applications')
    else:
        form = ApplicationForm(initial={
            'full_name': request.user.get_full_name(),
            'phone':     request.user.phone,
            'region':    request.user.region,
            'school':    request.user.school,
            'date_of_birth': request.user.date_of_birth,
        })

    return render(request, 'applications/apply.html', {'form': form, 'event': event})


@login_required
def my_applications_view(request):
    applications = Application.objects.filter(user=request.user).select_related('event')
    return render(request, 'applications/my_applications.html', {'applications': applications})


@login_required
def application_detail_view(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    return render(request, 'applications/detail.html', {'application': application})


@login_required
def withdraw_application_view(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    if application.status == 'pending':
        application.delete()
        messages.success(request, 'Your application has been withdrawn.')
    else:
        messages.error(request, 'You can only withdraw pending applications.')
    return redirect('my_applications')
