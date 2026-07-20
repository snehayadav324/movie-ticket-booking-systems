from datetime import datetime
import enum
from app import db
from werkzeug.security import generate_password_hash, check_password_hash
import json

class Role(enum.Enum):
    customer = 'customer'
    admin = 'admin'
    manager = 'manager'

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(30))
    role = db.Column(db.Enum(Role), default=Role.customer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    genre = db.Column(db.String(120))
    language = db.Column(db.String(60))
    duration_minutes = db.Column(db.Integer)
    release_date = db.Column(db.Date)
    poster_url = db.Column(db.String(400))
    trailer_url = db.Column(db.String(400))
    description = db.Column(db.Text)
    director = db.Column(db.String(200))
    cast = db.Column(db.Text)  # JSON list or comma-separated
    rating = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Theatre(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    city = db.Column(db.String(120))
    address = db.Column(db.String(400))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Screen(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    theatre_id = db.Column(db.Integer, db.ForeignKey('theatre.id'), nullable=False)
    name = db.Column(db.String(120))
    total_seats = db.Column(db.Integer)
    seat_map = db.Column(db.Text)  # store JSON layout

    theatre = db.relationship('Theatre', backref=db.backref('screens', lazy=True))

class Show(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    movie_id = db.Column(db.Integer, db.ForeignKey('movie.id'), nullable=False)
    screen_id = db.Column(db.Integer, db.ForeignKey('screen.id'), nullable=False)
    date = db.Column(db.Date)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    price = db.Column(db.Numeric(8,2))

    movie = db.relationship('Movie')
    screen = db.relationship('Screen')

class Seat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    screen_id = db.Column(db.Integer, db.ForeignKey('screen.id'), nullable=False)
    seat_label = db.Column(db.String(10))
    row = db.Column(db.String(5))
    number = db.Column(db.Integer)

class BookingStatus(enum.Enum):
    pending = 'pending'
    confirmed = 'confirmed'
    cancelled = 'cancelled'

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    show_id = db.Column(db.Integer, db.ForeignKey('show.id'), nullable=False)
    booking_time = db.Column(db.DateTime, default=datetime.utcnow)
    total_amount = db.Column(db.Numeric(8,2))
    status = db.Column(db.Enum(BookingStatus), default=BookingStatus.pending)

    user = db.relationship('User')
    show = db.relationship('Show')

class BookedSeat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'), nullable=False)
    seat_label = db.Column(db.String(10))

    booking = db.relationship('Booking', backref=db.backref('seats', lazy=True))

class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'))
    amount = db.Column(db.Numeric(8,2))
    payment_method = db.Column(db.String(50))
    payment_status = db.Column(db.String(50))
    transaction_id = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
