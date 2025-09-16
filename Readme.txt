LittleLemon Capstone Project
===========================

How to run
----------
1. Install pipenv: pip install pipenv
2. In project root: pipenv install
3. Start shell: pipenv shell
4. Set MySQL env variables (optional) or use SQLite fallback:
   - DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
5. Run migrations:
   python manage.py makemigrations
   python manage.py migrate
6. Create superuser (if needed):
   python manage.py createsuperuser
7. Run server:
   python manage.py runserver

API endpoints to test
---------------------
Authentication (Djoser):
- POST /api/auth/users/         -> register
- POST /api/auth/token/login/   -> obtain token

Menu API:
- GET  /api/menu-items/
- GET  /api/menu-items/{id}/
- POST /api/menu-items/         (admin)
- PUT  /api/menu-items/{id}/    (admin)
- DELETE /api/menu-items/{id}/  (admin)

Bookings API:
- GET  /api/bookings/           -> list (optional ?date=YYYY-MM-DD)
- GET  /api/bookings/?date=YYYY-MM-DD  -> bookings for a date
- POST /api/bookings/           -> create booking
- PUT  /api/bookings/{id}/
- DELETE /api/bookings/{id}/

Notes:
- The project supports MySQL via environment variables. If MySQL is not configured, it will run with SQLite (db.sqlite3).
- If you need credentials, run createsuperuser and add them to notes.txt.
