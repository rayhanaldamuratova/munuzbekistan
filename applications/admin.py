from django.contrib import admin
from django.utils import timezone
from .models import Application
from events.models import EventRegistration


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display  = ('full_name', 'event', 'region', 'school', 'telegram', 'status', 'submitted_at')
    list_filter   = ('status', 'event', 'region')
    search_fields = ('full_name', 'school', 'phone', 'telegram', 'user__username')
    readonly_fields = ('submitted_at', 'reviewed_at', 'user')
    ordering      = ('-submitted_at',)

    fieldsets = (
        ('Applicant', {
            'fields': ('user', 'full_name', 'date_of_birth', 'phone', 'telegram', 'region', 'school')
        }),
        ('MUN Details', {
            'fields': ('event', 'preferred_committee', 'motivation')
        }),
        ('Review', {
            'fields': ('status', 'admin_note', 'submitted_at', 'reviewed_at')
        }),
    )

    actions = ['approve_applications', 'reject_applications']

    def approve_applications(self, request, queryset):
        count = 0
        for app in queryset.filter(status='pending'):
            app.status = 'approved'
            app.reviewed_at = timezone.now()
            app.save()
            EventRegistration.objects.get_or_create(
                user=app.user, event=app.event,
                defaults={'confirmed': True}
            )
            count += 1
        self.message_user(request, f'{count} application(s) approved.')
    approve_applications.short_description = '✅ Approve selected applications'

    def reject_applications(self, request, queryset):
        updated = queryset.filter(status='pending').update(
            status='rejected', reviewed_at=timezone.now()
        )
        self.message_user(request, f'{updated} application(s) rejected.')
    reject_applications.short_description = '❌ Reject selected applications'

    def save_model(self, request, obj, form, change):
        if change and 'status' in form.changed_data:
            obj.reviewed_at = timezone.now()
            super().save_model(request, obj, form, change)
            if obj.status == 'approved':
                EventRegistration.objects.get_or_create(
                    user=obj.user, event=obj.event,
                    defaults={'confirmed': True}
                )
            elif obj.status in ('rejected', 'pending'):
                EventRegistration.objects.filter(user=obj.user, event=obj.event).delete()
        else:
            super().save_model(request, obj, form, change)
