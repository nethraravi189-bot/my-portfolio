# Service Booking and Management Portal

A beginner-friendly full-stack service booking application built with Python Flask, HTML, CSS and SQLite.

## Features
- Customer registration and login
- Browse available services
- Request an appointment for a selected date
- Customers can track booking status
- Protected admin dashboard
- Admin can view bookings, update booking status, add services and enable/disable services
- Passwords are stored as secure hashes
- Input validation and parameterized SQL queries

## Requirements
- Python 3.10 or newer
- VS Code (recommended)

## Run on Windows
1. Extract `ServiceBookingPortal.zip`.
2. Open the extracted `ServiceBookingPortal` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   `python -m venv venv`
5. Activate it in PowerShell:
   `.\venv\Scripts\Activate.ps1`
   If PowerShell blocks activation, run:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   Then activate again.
6. Install requirements:
   `pip install -r requirements.txt`
7. Start the application:
   `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

The database file `service_portal.db` is created automatically on first run using `schema.sql`.

## Demo admin login
- Email: `admin@serviceportal.com`
- Password: `Admin@123`

Customers can create their own account using the Register page.

## SQL script
`schema.sql` contains the database tables, constraints, relationships and indexes. The application uses SQLite, so open/import this script with an SQLite-compatible database tool.

## Important
This is an educational prototype for internship evaluation. Before public deployment, configure a strong secret key, use HTTPS, add CSRF protection, and review production security settings.
