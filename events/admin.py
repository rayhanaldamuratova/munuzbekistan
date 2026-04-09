from django.contrib import admin
from .models import Event, EventRegistration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'start_date', 'location', 'registered_count', 'capacity')
    list_filter = ('status', 'is_featured')
    search_fields = ('title', 'location')
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'short_description', 'description', 'image', 'is_featured')
        }),
        ('Date & Location', {
            'fields': ('location', 'start_date', 'end_date', 'status', 'capacity')
        }),
        ('Motivation Letter', {
            'fields': ('motivation_theme',),
            'description': 'Set the essay theme/question that delegates must answer in their motivation letter.',
        }),
    )

@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'registered_at', 'confirmed')
    list_filter = ('confirmed',)
