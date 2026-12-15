# Bookies — mini book store (Django)

Flash-sale book shop: filters by category, location and price, search, session cart, admin panel.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed            # demo books
python manage.py createsuperuser # for /admin/
python manage.py runserver
```
Open http://127.0.0.1:8000/ (admin: /admin/).
