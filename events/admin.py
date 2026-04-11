from django.contrib import admin
from .models import Event, EventRegistration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'start_date', 'location', 'price_display', 'registered_count', 'capacity')
    list_filter = ('status', 'is_featured')
    search_fields = ('title', 'location')
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'short_description', 'description', 'image', 'is_featured')
        }),
        ('Date & Location', {
            'fields': ('location', 'start_date', 'end_date', 'status', 'capacity')
        }),
        ('Registration Fee', {
            'fields': ('price', 'price_currency'),
            'description': 'Set the registration fee. Leave price empty if the event is free.',
        }),
        ('Motivation Letter', {
            'fields': ('motivation_theme',),
            'description': 'Set the essay theme/question delegates must answer.',
        }),
    )

@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'registered_at', 'confirmed')
    list_filter = ('confirmed',)
