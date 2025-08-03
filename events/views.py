from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Event, Attendee
from .serializers import EventSerializer, AttendeeSerializer
from django.utils.timezone import now

class EventCreateListView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        return Event.objects.filter(start_time__gte=now())

class AttendeeRegisterView(generics.CreateAPIView):
    serializer_class = AttendeeSerializer

    def create(self, request, *args, **kwargs):
        event_id = kwargs.get('event_id')
        event = Event.objects.get(pk=event_id)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)


        email = serializer.validated_data.get('email')

        # Debug prints
        print("Registering email:", email)
        print("Existing attendees:", list(Attendee.objects.filter(event=event).values_list('email', flat=True)))


        if event.attendees.count() >= event.max_capacity:
            raise ValidationError('Event is at full capacity')

        email = serializer.validated_data.get('email')
        if Attendee.objects.filter(email=email, event=event).exists():
            raise ValidationError('This email is already registered for the event')

        attendee = serializer.save(event=event)

        return Response(
            {
                "message": "Registration successful",
                "attendee": AttendeeSerializer(attendee).data
            },
            status=status.HTTP_201_CREATED
        )
   


class AttendeeListView(generics.ListAPIView):
    serializer_class = AttendeeSerializer

    def get_queryset(self):
        event_id = self.kwargs.get('event_id')
        return Attendee.objects.filter(event_id=event_id)
