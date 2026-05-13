# Social Network Trip Planner — Python Backend

A Flask-based REST API for social trip planning.

## Setup
```bash
pip install -r requirements.txt
python src/app.py
```

## Endpoints
- `GET  /trips` — list all trips
- `POST /trips` — create a trip
- `GET  /users/<id>/trips` — get trips for a user
