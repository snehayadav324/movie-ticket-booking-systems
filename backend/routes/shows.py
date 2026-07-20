from flask import Blueprint, request, jsonify, render_template
from app import db
from models import Show, Screen, Seat, BookedSeat
from utils.seat_lock import SeatLock

shows_bp = Blueprint('shows', __name__, template_folder='../templates')

@shows_bp.route('/<int:show_id>/seats')
def show_seats(show_id):
    # This returns a simple seat layout and booked seats
    show = Show.query.get_or_404(show_id)
    screen = show.screen
    # seat_map may contain layout JSON; for now return a default
    # find booked seats
    booked = BookedSeat.query.join('booking').filter(BookedSeat.booking.has(show_id=show_id)).all()
    booked_labels = [b.seat_label for b in booked]
    return render_template('seat_selection.html', show=show, booked=booked_labels)

@shows_bp.route('/<int:show_id>/lock', methods=['POST'])
def lock_seats(show_id):
    data = request.get_json() or {}
    seats = data.get('seats', [])
    user_id = data.get('user_id')
    lock = SeatLock()
    lock_id = lock.lock(show_id, seats, user_id)
    if not lock_id:
        return jsonify({'error': 'Some seats could not be locked'}), 409
    return jsonify({'lock_id': lock_id}), 200
