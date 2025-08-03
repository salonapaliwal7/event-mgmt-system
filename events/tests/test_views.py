import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from events.models import Event, Attendee
from django.utils.timezone import now, timedelta


@pytest.mark.django_db
def test_create_event():
    client = APIClient()
    url = reverse('event-create-list')

    data = {
        "name": "Test Event",
        "location": "Online",
        "start_time" : (now() + timedelta(days=1)).astimezone().isoformat(),
        "end_time" : (now() + timedelta(days=1, hours=2)).astimezone().isoformat(),
        "max_capacity": 100
    }

    response = client.post(url, data, format='json')
    assert response.status_code == 201
    assert Event.objects.count() == 1


@pytest.mark.django_db
def test_get_upcoming_events():
    client = APIClient()

    # Past event
    Event.objects.create(
        name="Old Event",
        location="Delhi",
        start_time=now() - timedelta(days=2),
        end_time=now() - timedelta(days=1),
        max_capacity=50
    )

    # Upcoming event
    future_event = Event.objects.create(
        name="Future Event",
        location="Mumbai",
        start_time=now() + timedelta(days=2),
        end_time=now() + timedelta(days=3),
        max_capacity=50
    )

    url = reverse('event-create-list')
    response = client.get(url)

    assert response.status_code == 200
    assert any(ev["name"] == "Future Event" for ev in response.json()["results"])


@pytest.mark.django_db
def test_register_attendee():
    client = APIClient()
    event = Event.objects.create(
        name="Test Conf",
        location="Pune",
        start_time=now() + timedelta(days=1),
        end_time=now() + timedelta(days=2),
        max_capacity=2
    )

    url = reverse('attendee-register', kwargs={'event_id': event.id})
    data = {
        "name": "John Doe",
        "email": "john@example.com"
    }

    response = client.post(url, data, format='json')
    assert response.status_code == 201
    assert Attendee.objects.count() == 1


@pytest.mark.django_db
def test_prevent_duplicate_attendee():
    client = APIClient()
    event = Event.objects.create(
        name="Repeat Event",
        location="Goa",
        start_time=now() + timedelta(days=1),
        end_time=now() + timedelta(days=2),
        max_capacity=5
    )

    Attendee.objects.create(name="John", email="john@example.com", event=event)

    url = reverse('attendee-register', kwargs={'event_id': event.id})
    data = {
        "name": "John",
        "email": "john@example.com"
    }

    response = client.post(url, data, format='json')
    assert response.status_code == 400
    assert "already registered" in str(response.content)


@pytest.mark.django_db
def test_attendee_list_pagination():
    client = APIClient()
    event = Event.objects.create(
        name="Paged Event",
        location="Kolkata",
        start_time=now() + timedelta(days=1),
        end_time=now() + timedelta(days=2),
        max_capacity=50
    )

    # Create 15 attendees
    for i in range(15):
        Attendee.objects.create(
            name=f"User{i}",
            email=f"user{i}@example.com",
            event=event
        )

    url = reverse('attendee-list', kwargs={'event_id': event.id})
    response = client.get(url)

    assert response.status_code == 200
    assert "results" in response.json()
    assert len(response.json()["results"]) <= 10  # Default page size
