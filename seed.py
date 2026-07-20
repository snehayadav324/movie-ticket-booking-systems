from app import create_app, db
from models import User, Movie, Theatre, Screen, Show
from datetime import date, time

app = create_app()

with app.app_context():
    db.create_all()
    # create admin if not exists
    if not User.query.filter_by(email='admin@example.com').first():
        admin = User(name='Admin', email='admin@example.com')
        admin.set_password('Password123!')
        admin.role = None
        from models import Role
        admin.role = Role.admin
        db.session.add(admin)
        db.session.commit()

    # add sample movie
    if not Movie.query.first():
        m = Movie(title='Sample Movie', genre='Drama', language='English', duration_minutes=120, release_date=date.today())
        db.session.add(m)
        db.session.commit()

    # sample theatre and screen
    if not Theatre.query.first():
        t = Theatre(name='PVR Cinemas', city='Mumbai', address='Sample Address')
        db.session.add(t)
        db.session.commit()
        s = Screen(theatre_id=t.id, name='Screen 1', total_seats=100, seat_map='')
        db.session.add(s)
        db.session.commit()
        sh = Show(movie_id=m.id, screen_id=s.id, date=date.today(), start_time=time(18,0), end_time=time(20,0), price=200)
        db.session.add(sh)
        db.session.commit()

    print('Seed complete. Admin: admin@example.com / Password123!')
