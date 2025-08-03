# 🗓️ Event Management System - Django Backend

This is a simplified backend system for managing events and attendees using Django and Django REST Framework. It supports event creation, attendee registration with validations, timezone handling, pagination, and auto-generated API documentation via Swagger.

---

## 📌 Features

- Create and list upcoming events
- Register attendees for specific events
- Prevent duplicate registrations and overbooking
- Timezone-aware datetime fields (IST)
- Pagination on attendee list
- Clean architecture (views, models, serializers, services)
- Swagger/OpenAPI documentation
- Unit tests with 'pytest'

---

## ⚙️ Tech Stack

- Python 3.11+
- Django 5.x
- Django REST Framework
- PostgreSQL
- drf-yasg (for Swagger UI)
- Pytest

---

## 🚀 Setup Instructions

### 🔧 1. Clone the Repo
```
git clone https://github.com/salonapaliwal7/event-mgmt-system.git
cd event-management-backend
```

### 🐍 2. Create and Activate Virtual Environment
```
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

### 📦 3. Install Dependencies
```
pip install -r requirements.txt
```

### 🛠️ 4. Configure PostgreSQL (in settings.py)
```
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'event_db',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```
CREATE DATABASE event_db;

### 📂 5. Apply Migrations
```
python manage.py makemigrations
python manage.py migrate
```

### 🚦 6. Run the Server
```
python manage.py runserver
Visit: http://localhost:8000
```



🧪 Run Tests
```
pytest
```


🧾 API Endpoints

📍 1. Create Event
```
curl --location 'http://localhost:8000/events/' \
--header 'Content-Type: application/json' \
--data '{
  "name": "Global Tech Talk",
  "location": "Zoom",
  "start_time": "2025-09-01T06:00:00Z",
  "end_time": "2025-09-01T09:00:00Z",
  "max_capacity": 3
}'
```

📍 2. List Upcoming Events
```
curl --location 'http://localhost:8000/events/'
```


📍 3. Register Attendee for Event

```
curl --location 'http://localhost:8000/events/1/register/' \
--header 'Content-Type: application/json' \
--data-raw '{
  "name": "Smith",
  "email": "smith@example.com"
}'
```

📍 4. List Attendees for Event
```
curl http://localhost:8000/1/attendees/
```

📍 5. API Docs (Swagger)
```
Visit: http://localhost:8000/swagger/
```


🧠 Assumptions
1. Time is stored in UTC, but always displayed in IST (Asia/Kolkata).
2. Duplicate event creation is prevented using (name, location, start_time, end_time) uniqueness.
3. A given email can register only once per event.
4. Capacity limits are strictly enforced (no overbooking).
5. All date-time validations are relative to current time (timezone.now()).

