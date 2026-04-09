from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('events/', views.events_view, name='events'),
    path('events/<int:pk>/', views.event_detail_view, name='event_detail'),
    path('events/<int:pk>/register/', views.register_for_event, name='register_event'),
    path('events/<int:pk>/unregister/', views.unregister_from_event, name='unregister_event'),
]
