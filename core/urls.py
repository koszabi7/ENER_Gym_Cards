from django.urls import path
from .views import book_appointment_api # Itt frissítsd a nevet

urlpatterns = [
    path('api/meeting/', book_appointment_api, name='book_meetings'),
]