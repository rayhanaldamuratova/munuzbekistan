from django.shortcuts import render
from .models import Partner

def partners_view(request):
    partners = Partner.objects.filter(is_active=True)
    gold = partners.filter(tier='gold')
    silver = partners.filter(tier='silver')
    bronze = partners.filter(tier='bronze')
    supporters = partners.filter(tier='supporter')
    return render(request, 'partners/list.html', {
        'gold': gold, 'silver': silver, 'bronze': bronze, 'supporters': supporters
    })
