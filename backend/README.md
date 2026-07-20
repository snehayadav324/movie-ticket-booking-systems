# backend Flask app scaffold for Movie Ticket Booking System

This directory contains a minimal Flask application scaffold using SQLite and SQLAlchemy.

Run locally:

1. Create a virtual environment and install requirements:
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt

2. Copy .env.example to .env and adjust settings if needed.

3. Initialize the database and create a seeded admin user:
   python seed.py

4. Run the app:
   flask run --host=0.0.0.0 --port=5000

App structure:
- app.py: application factory and blueprint registration
- config.py: configuration (reads from .env)
- models.py: SQLAlchemy models
- routes/: blueprint modules for auth, movies, shows, bookings
- utils/seat_lock.py: simple seat lock implementation (Redis if configured)
- templates/: Bootstrap 5 templates
- static/: CSS and JS (seat selection client)
- requirements.txt, .env.example
