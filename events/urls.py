from django.urls import path
from .views import EventCreateListView, AttendeeRegisterView, AttendeeListView

urlpatterns = [
    path('', EventCreateListView.as_view(), name='event-create-list'),
    path('<int:event_id>/register/', AttendeeRegisterView.as_view(), name='attendee-register'),
    path('<int:event_id>/attendees/', AttendeeListView.as_view(), name='attendee-list'),
]
