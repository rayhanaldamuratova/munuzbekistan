from django.urls import path
from . import views
urlpatterns = [
    path('partners/', views.partners_view, name='partners'),
]
