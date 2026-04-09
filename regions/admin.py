from django.contrib import admin
from .models import Region
@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'delegate_count', 'is_active')
