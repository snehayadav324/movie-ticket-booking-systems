from flask import Blueprint, request, jsonify, render_template
from app import db
from models import Movie

movies_bp = Blueprint('movies', __name__, template_folder='../templates')

@movies_bp.route('/')
def list_movies():
    q = request.args.get('q')
    if q:
        movies = Movie.query.filter(Movie.title.ilike(f"%{q}%"))
    else:
        movies = Movie.query
    movies = movies.limit(50).all()
    return render_template('movies_list.html', movies=movies)

@movies_bp.route('/<int:movie_id>')
def movie_detail(movie_id):
    m = Movie.query.get_or_404(movie_id)
    return render_template('movie_detail.html', movie=m)

# Admin endpoints (simplified)
@movies_bp.route('/admin/create', methods=['POST'])
def create_movie():
    data = request.form
    m = Movie(title=data.get('title'))
    db.session.add(m)
    db.session.commit()
    return jsonify({'id': m.id}), 201
