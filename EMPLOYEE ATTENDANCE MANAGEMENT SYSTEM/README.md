# Employee Attendance Management System

## Project Description
A Django REST Framework-based Employee Attendance Management System that allows users to manage employee details and track daily attendance.

## Technologies Used
- Python
- Django
- Django REST Framework
- SQLite
- Postman

## Features
- Add Employee
- View All Employees
- View Employee by ID
- Update Employee Details
- Partially Update Employee Details
- Delete Employee
- Mark Employee Attendance
- View Attendance Records
- Update Attendance
- Delete Attendance
- Employee and Attendance Data Validation

## API Endpoints

### Employee APIs
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/employees/` | Get all employees |
| GET | `/api/employees/{id}/` | Get employee by ID |
| POST | `/api/employees/` | Create employee |
| PUT | `/api/employees/{id}/` | Update employee |
| PATCH | `/api/employees/{id}/` | Partially update employee |
| DELETE | `/api/employees/{id}/` | Delete employee |

### Attendance APIs
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/attendance/` | Get all attendance |
| GET | `/api/attendance/{id}/` | Get attendance by ID |
| POST | `/api/attendance/` | Create attendance |
| PUT | `/api/attendance/{id}/` | Update attendance |
| PATCH | `/api/attendance/{id}/` | Partially update attendance |
| DELETE | `/api/attendance/{id}/` | Delete attendance |

## Installation and Setup

1. Clone the repository.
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

## API Testing
All APIs were tested using Postman.

## Developer
Arshil Shaikh