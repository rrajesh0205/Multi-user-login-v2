# Login + blog

The Login and blog-version1.3 projects merged into one Django app. The blog only opens after signing in.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
```

Then open http://localhost:8000. Run the tests with `.venv\Scripts\python manage.py test`.

Data is stored in `db.sqlite3` by default. Set `DATABASE_URL` to use PostgreSQL. With `DEBUG=0`, set `SECRET_KEY` too.
