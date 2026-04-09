from django.db import models
from django.conf import settings


class Application(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    EXPERIENCE_CHOICES = [
        ('beginner',     'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced',     'Advanced'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    event = models.ForeignKey(
        'events.Event',
        on_delete=models.CASCADE,
        related_name='applications'
    )

    full_name       = models.CharField(max_length=200)
    date_of_birth   = models.DateField()
    phone           = models.CharField(max_length=20)
    region          = models.CharField(max_length=100)
    school          = models.CharField(max_length=200)

    preferred_committee = models.CharField(max_length=200)
    motivation          = models.TextField()

    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_note = models.TextField(blank=True, help_text='Optional note from admin to applicant')

    submitted_at = models.DateTimeField(auto_now_add=True)
    reviewed_at  = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-submitted_at']
        unique_together = ('user', 'event')

    def __str__(self):
        return f"{self.full_name} → {self.event.title} [{self.status}]"
