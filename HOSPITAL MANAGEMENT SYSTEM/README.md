# Hospital Management System

## Project Overview
A Hospital Management System built using Python, Django, and Django REST Framework. It provides REST APIs to manage hospital operations.

## Technologies Used
- Python
- Django
- Django REST Framework
- SQLite
- Postman

## Features
- Department Management
- Doctor Management
- Patient Management
- Appointment Management
- Medical Record Management
- Prescription Management
- Billing Management
- API Validation
- Django Admin Customization

## API Endpoints

| Module | Endpoint |
|---|---|
| Departments | `/api/departments/` |
| Doctors | `/api/doctors/` |
| Patients | `/api/patients/` |
| Appointments | `/api/appointments/` |
| Medical Records | `/api/medical-records/` |
| Prescriptions | `/api/prescriptions/` |
| Billings | `/api/billings/` |

## Installation

1. Clone or download the project.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

## Project URLs
- Home: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`
- APIs: `http://127.0.0.1:8000/api/`

## Author
Arshil Shaikh