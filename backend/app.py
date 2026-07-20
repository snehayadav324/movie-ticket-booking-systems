from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_session import Session
from config import Config

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # ensure instance folder exists
    try:
        app.instance_path
    except Exception:
        pass

    db.init_app(app)
    migrate.init_app(app, db)
    Session(app)

    # register blueprints
    from routes.auth import auth_bp
    from routes.movies import movies_bp
    from routes.shows import shows_bp
    from routes.bookings import bookings_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(movies_bp, url_prefix="/movies")
    app.register_blueprint(shows_bp, url_prefix="/shows")
    app.register_blueprint(bookings_bp, url_prefix="/bookings")

    @app.route('/')
    def index():
        from models import Movie
        movies = Movie.query.limit(12).all()
        return app.jinja_env.get_template('home.html').render(movies=movies)

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
