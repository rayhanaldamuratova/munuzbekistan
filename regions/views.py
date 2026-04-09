from django.shortcuts import render
from .models import Region

def regions_view(request):
    regions = Region.objects.filter(is_active=True)
    return render(request, 'regions/list.html', {'regions': regions})
