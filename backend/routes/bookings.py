from flask import Blueprint, request, jsonify
from app import db
from models import Booking, BookedSeat, Show

bookings_bp = Blueprint('bookings', __name__)

@bookings_bp.route('/create', methods=['POST'])
def create_booking():
    data = request.get_json() or {}
    user_id = data.get('user_id')
    show_id = data.get('show_id')
    seats = data.get('seats', [])
    total = data.get('total')
    # Create booking (pending)
    b = Booking(user_id=user_id, show_id=show_id, total_amount=total)
    db.session.add(b)
    db.session.commit()
    for s in seats:
        bs = BookedSeat(booking_id=b.id, seat_label=s)
        db.session.add(bs)
    b.status = 'confirmed'
    db.session.commit()
    return jsonify({'booking_id': b.id}), 201

@bookings_bp.route('/<int:user_id>')
def user_bookings(user_id):
    bookings = Booking.query.filter_by(user_id=user_id).all()
    result = []
    for b in bookings:
        result.append({'id': b.id, 'show_id': b.show_id, 'status': b.status.value if hasattr(b.status,'value') else str(b.status)})
    return jsonify(result)
