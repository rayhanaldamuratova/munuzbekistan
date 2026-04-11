from django.db import models
from django.conf import settings


class Event(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    short_description = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    location = models.CharField(max_length=200)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    capacity = models.PositiveIntegerField(default=100)
    is_featured = models.BooleanField(default=False)
    motivation_theme = models.TextField(
        blank=True,
        verbose_name='Motivation Letter Theme',
        help_text='The essay topic/question delegates must write about.'
    )
    # Price field
    price = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True,
        verbose_name='Registration Fee',
        help_text='Leave empty if the event is free.'
    )
    price_currency = models.CharField(
        max_length=10, default='UZS',
        verbose_name='Currency',
        help_text='e.g. UZS, USD'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return self.title

    @property
    def registered_count(self):
        return self.registrations.count()

    @property
    def spots_left(self):
        return self.capacity - self.registered_count

    @property
    def price_display(self):
        if self.price is None or self.price == 0:
            return 'Free'
        return f"{self.price:,.0f} {self.price_currency}"


class EventRegistration(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='registrations')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    registered_at = models.DateTimeField(auto_now_add=True)
    confirmed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'event')

    def __str__(self):
        return f"{self.user.username} → {self.event.title}"
