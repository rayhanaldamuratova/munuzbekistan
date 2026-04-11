from django.db import models
from django.conf import settings


class Application(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications'
    )
    event = models.ForeignKey(
        'events.Event', on_delete=models.CASCADE, related_name='applications'
    )

    # Personal info
    full_name     = models.CharField(max_length=200)
    date_of_birth = models.DateField()
    phone         = models.CharField(max_length=20)
    region        = models.CharField(max_length=100)
    school        = models.CharField(max_length=200)

    # Telegram
    telegram      = models.CharField(
        max_length=100, blank=True,
        verbose_name='Telegram Username',
        help_text='Your Telegram username without @, e.g. john_doe'
    )

    # MUN-specific
    preferred_committee = models.CharField(max_length=200)
    motivation          = models.TextField()

    # Status
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_note = models.TextField(blank=True)

    submitted_at = models.DateTimeField(auto_now_add=True)
    reviewed_at  = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-submitted_at']
        unique_together = ('user', 'event')

    def __str__(self):
        return f"{self.full_name} → {self.event.title} [{self.status}]"
