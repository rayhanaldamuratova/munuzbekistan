from django.db import models

class Partner(models.Model):
    TIER_CHOICES = [('gold', 'Gold'), ('silver', 'Silver'), ('bronze', 'Bronze'), ('supporter', 'Supporter')]
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='partners/', blank=True, null=True)
    website = models.URLField(blank=True)
    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default='supporter')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name
