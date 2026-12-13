# Service Booking and Management Portal

A beginner-friendly full-stack web application that allows customers to browse services, book appointments, and track booking status. Administrators can manage service listings and customer bookings.

## 1. Project Features

- Customer registration and login
- Browse available services
- Book appointments for selected dates
- View and track booking status
- Protected admin dashboard
- Admin can view bookings and update booking status
- Admin can add, enable, and disable services
- Secure password hashing
- Input validation and parameterized SQL queries

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling |
| SQLite | Database |
| Git & GitHub | Version control and repository hosting |

## 3. Prerequisites

Install the following before running the project:

- Python 3.10 or newer
- Git
- Visual Studio Code (recommended)
- A web browser

## 4. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/nethraravi189-bot/my-portfolio.git
```

### Step 2: Open the project folder

```bash
cd my-portfolio
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python app.py
```

### Step 7: Open in browser

Visit:

http://127.0.0.1:5000

## 5. Project Folder Structure

```text
ServiceBookingPortal/
│
├── app.py
├── schema.sql
├── requirements.txt
├── README.md
├── PROJECT_BRIEF.md
├── .gitignore
│
├── static/
│   └── style.css
│
└── templates/
    ├── 404.html
    ├── admin.html
    ├── base.html
    ├── book.html
    ├── index.html
    ├── login.html
    ├── my_bookings.html
    ├── register.html
    └── services.html
```

## 6. Database Setup

- The project uses SQLite as its database.
- The SQL database structure is defined in `schema.sql`.
- The database file `service_portal.db` is created automatically when the application initializes the database for the first time.
- The application uses the database to store customer information, services, and booking records.
- No separate database server is required.

## 7. Demo Admin Login

**Email:** admin@serviceportal.com

**Password:** Admin@123

Customers can register through the Register page and use their own accounts to book services.

## 8. Testing Commands

Check Python syntax:

```bash
python -m compileall app.py
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

### Manual Testing Checklist

- Open the home page.
- Browse available services.
- Register a new customer account.
- Log in using customer credentials.
- Book a service.
- Check the booking in My Bookings.
- Log in as admin.
- View booking requests.
- Update booking status.
- Add a new service.

## 9. Version Control

This project is maintained using Git and GitHub.

- Repository: https://github.com/nethraravi189-bot/my-portfolio
- Main branch: `main`
- Git is used to track project changes.
- Meaningful commits are maintained to document development progress.

## 10. Security and Future Improvements

This project is an educational prototype developed for internship evaluation.

Before production deployment:

- Configure a strong secret key using environment variables.
- Enable HTTPS.
- Add CSRF protection.
- Review authentication and authorization security.
- Configure production database and server settings.

## 11. License

This project is created for educational and learning purposes.