import os
import sqlite3
from functools import wraps
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash, g
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "service_portal.db")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-before-production")

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")
    with open(os.path.join(BASE_DIR, "schema.sql"), "r", encoding="utf-8") as f:
        db.executescript(f.read())
    admin = db.execute("SELECT id FROM users WHERE email = ?", ("admin@serviceportal.com",)).fetchone()
    if not admin:
        db.execute(
            "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
            ("Portal Admin", "admin@serviceportal.com",
             generate_password_hash("Admin@123"), "admin")
        )
    count = db.execute("SELECT COUNT(*) FROM services").fetchone()[0]
    if count == 0:
        sample_services = [
            ("Home Cleaning", "Professional cleaning for homes and apartments.", 799),
            ("AC Service", "Basic air-conditioner inspection and servicing.", 599),
            ("Plumbing", "General plumbing inspection and minor repairs.", 399),
            ("Electrical Repair", "Basic electrical inspection and repair service.", 499),
        ]
        db.executemany("INSERT INTO services (name, description, price) VALUES (?, ?, ?)", sample_services)
    db.commit()
    db.close()

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        if session.get("role") != "admin":
            flash("Admin access only.", "danger")
            return redirect(url_for("index"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def index():
    services = get_db().execute(
        "SELECT * FROM services WHERE active = 1 ORDER BY id DESC LIMIT 3"
    ).fetchall()
    return render_template("index.html", services=services)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter your name, a valid email and a password with at least 6 characters.", "danger")
            return render_template("register.html")
        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, 'customer')",
                (name, email, generate_password_hash(password))
            )
            db.commit()
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That email is already registered.", "danger")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]
            flash("Welcome back, " + user["name"] + "!", "success")
            return redirect(url_for("admin_dashboard" if user["role"] == "admin" else "services"))
        flash("Incorrect email or password.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))

@app.route("/services")
def services():
    items = get_db().execute("SELECT * FROM services WHERE active = 1 ORDER BY name").fetchall()
    return render_template("services.html", services=items)

@app.route("/book/<int:service_id>", methods=["GET", "POST"])
@login_required
def book_service(service_id):
    db = get_db()
    service = db.execute("SELECT * FROM services WHERE id = ? AND active = 1", (service_id,)).fetchone()
    if not service:
        flash("Service not found.", "danger")
        return redirect(url_for("services"))
    if request.method == "POST":
        booking_date = request.form.get("booking_date", "")
        notes = request.form.get("notes", "").strip()
        try:
            chosen = datetime.strptime(booking_date, "%Y-%m-%d")
            if chosen.date() < datetime.now().date():
                raise ValueError
        except ValueError:
            flash("Please choose a valid date that is not in the past.", "danger")
            return render_template("book.html", service=service, now=datetime.now().strftime("%Y-%m-%d"))
        db.execute(
            "INSERT INTO bookings (user_id, service_id, booking_date, notes, status) VALUES (?, ?, ?, ?, 'Pending')",
            (session["user_id"], service_id, booking_date, notes)
        )
        db.commit()
        flash("Booking request submitted successfully.", "success")
        return redirect(url_for("my_bookings"))
    return render_template("book.html", service=service, now=datetime.now().strftime("%Y-%m-%d"))

@app.route("/my-bookings")
@login_required
def my_bookings():
    items = get_db().execute("""
        SELECT b.*, s.name AS service_name, s.price
        FROM bookings b JOIN services s ON b.service_id = s.id
        WHERE b.user_id = ? ORDER BY b.created_at DESC
    """, (session["user_id"],)).fetchall()
    return render_template("my_bookings.html", bookings=items)

@app.route("/admin")
@admin_required
def admin_dashboard():
    db = get_db()
    bookings = db.execute("""
        SELECT b.*, u.name AS customer_name, u.email, s.name AS service_name
        FROM bookings b
        JOIN users u ON b.user_id = u.id
        JOIN services s ON b.service_id = s.id
        ORDER BY b.created_at DESC
    """).fetchall()
    services = db.execute("SELECT * FROM services ORDER BY id DESC").fetchall()
    counts = {
        "total": db.execute("SELECT COUNT(*) FROM bookings").fetchone()[0],
        "pending": db.execute("SELECT COUNT(*) FROM bookings WHERE status='Pending'").fetchone()[0],
        "customers": db.execute("SELECT COUNT(*) FROM users WHERE role='customer'").fetchone()[0],
        "services": db.execute("SELECT COUNT(*) FROM services WHERE active=1").fetchone()[0],
    }
    return render_template("admin.html", bookings=bookings, services=services, counts=counts)

@app.route("/admin/booking/<int:booking_id>/status", methods=["POST"])
@admin_required
def update_booking(booking_id):
    status = request.form.get("status", "")
    allowed = {"Pending", "Approved", "Rejected", "Completed"}
    if status not in allowed:
        flash("Invalid booking status.", "danger")
    else:
        db = get_db()
        cur = db.execute("UPDATE bookings SET status=? WHERE id=?", (status, booking_id))
        db.commit()
        flash("Booking status updated." if cur.rowcount else "Booking not found.", "success" if cur.rowcount else "danger")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/service/add", methods=["POST"])
@admin_required
def add_service():
    name = request.form.get("name", "").strip()
    description = request.form.get("description", "").strip()
    try:
        price = float(request.form.get("price", ""))
        if not name or price < 0:
            raise ValueError
    except ValueError:
        flash("Enter a service name and a valid non-negative price.", "danger")
        return redirect(url_for("admin_dashboard"))
    db = get_db()
    db.execute("INSERT INTO services (name, description, price) VALUES (?, ?, ?)", (name, description, price))
    db.commit()
    flash("New service added.", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/service/<int:service_id>/toggle", methods=["POST"])
@admin_required
def toggle_service(service_id):
    db = get_db()
    db.execute("UPDATE services SET active = CASE WHEN active=1 THEN 0 ELSE 1 END WHERE id=?", (service_id,))
    db.commit()
    flash("Service availability updated.", "success")
    return redirect(url_for("admin_dashboard"))

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    if not os.path.exists(DATABASE):
        init_db()
    app.run(debug=True)
