from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from django.views.i18n import set_language

handler404 = 'munuz.views.handler404'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/set-language/', set_language, name='set_language'),
    path('404/', TemplateView.as_view(template_name='404.html')),
    path('', include('events.urls')),
    path('', include('accounts.urls')),
    path('', include('partners.urls')),
    path('', include('applications.urls')),
    path('password-change/', auth_views.PasswordChangeView.as_view(
        template_name='accounts/password_change.html',
        success_url='/dashboard/settings/'
    ), name='password_change'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
