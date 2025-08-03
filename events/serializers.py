from rest_framework import serializers
from .models import Event, Attendee
from django.utils import timezone
from pytz import timezone as pytz_timezone


IST = pytz_timezone('Asia/Kolkata')

class EventSerializer(serializers.ModelSerializer):

    class Meta:
        model = Event
        fields = '__all__'

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['start_time'] = instance.start_time.astimezone(IST).isoformat()
        representation['end_time'] = instance.end_time.astimezone(IST).isoformat()
        return representation   

    def validate(self, data):
        now = timezone.now()

        start = data.get('start_time')
        end = data.get('end_time')

        if not start or not end:
            raise serializers.ValidationError("Both start_time and end_time are required.")
        
        if start < now:
            raise serializers.ValidationError("Start time must be in the future.")
        if end < now:
            raise serializers.ValidationError("End time must be in the future.")
        if end <= start:
            raise serializers.ValidationError("End time must be after start time.")

        return data

class AttendeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendee
        fields = ['name','email']
        extra_kwargs = {
            'event': {'required': False}
        }
