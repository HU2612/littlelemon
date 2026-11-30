# Little Lemon Restaurant Web App & REST API

Full-stack web application and RESTful API built with **Django**, **Django REST Framework (DRF)**, **Djoser**, and **MySQL** for the Little Lemon capstone project.

## Features
- **Full-Stack Web Pages**: Home, About, Menu, Single Menu Item details, Table Reservation (`book.html`), and All Reservations (`reservations.html`).
- **Dynamic Table Booking**: Asynchronous Fetch API booking form that checks existing reservations by date and disables already-booked hourly slots in real time.
- **RESTful API Endpoints**:
  - `GET/POST /api/menu-items/` — List or create menu items.
  - `GET/PUT/PATCH/DELETE /api/menu-items/<id>` — Retrieve, update, or delete a specific menu item.
  - `GET/POST/PUT/DELETE /restaurant/booking/tables/` — Protected table booking CRUD endpoints (`IsAuthenticated`).
- **Token Authentication**: User registration and token login powered by Djoser (`/auth/users/`, `/auth/token/login/`).

## Setup Instructions
1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure MySQL in `littlelemon/settings.py` (create a database named `littlelemon`).
4. Run migrations and start the server:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
5. Run unit tests:
   ```bash
   python manage.py test
   ```
