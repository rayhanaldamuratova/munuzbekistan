from django.urls import path
from . import views

urlpatterns = [
    path('events/<int:event_pk>/apply/', views.apply_view, name='apply'),
    path('dashboard/applications/', views.my_applications_view, name='my_applications'),
    path('dashboard/applications/<int:pk>/', views.application_detail_view, name='application_detail'),
    path('dashboard/applications/<int:pk>/withdraw/', views.withdraw_application_view, name='withdraw_application'),
]
