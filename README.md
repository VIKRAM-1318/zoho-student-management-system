# Zoho Creator — Student Management System

A student management and attendance analytics application built on Zoho Creator with Deluge scripting, automated attendance percentage formulas, pivot reporting, and role-based access control.

## Overview

The application centralizes student registration, faculty directory management, and daily attendance tracking into a unified Zoho Creator workspace (`Student_Management_System-production.ds`). It includes automated `Present_Flag` calculation for attendance percentage rollups, printable A4 attendance reports, and environment-staged deployment (`Development -> Stage -> Production`).

## Key Features

- **Student Registration Form** — captures student ID, name, department, academic year, and contact details.
- **Faculty Management** — tracks faculty profiles, unique email validation, department assignments, and `ACTIVE`/`INACTIVE` status.
- **Attendance Tracking System** — links `Student` and `Faculty` lookups with date and `PRESENT`/`ABSENT` status.
- **Automated Attendance Percentage** — computes `Present_Flag` (`if(STATUS == "PRESENT", 1, 0)`) for aggregate and pivot percentage reports.
- **Role-Based Access Control** — separates administrative, faculty, and reporting permissions across Zoho Creator profiles.
- **Static Deluge Validator** — `scripts/validate_deluge.py` verifies balanced braces, required form definitions, and formula/picklist consistency offline.

## Architecture & Data Model

```mermaid
erDiagram
    STUDENT ||--o{ ATTENDANCE : "has records"
    FACULTY ||--o{ ATTENDANCE : "marks"
    STUDENT {
        autonumber Student_ID
        string Student_Name
        string Department
        string YEAR_field
        string Phone_Number
    }
    FACULTY {
        autonumber Faculty_ID
        string Faculty_Name
        email Email
        string Department
        picklist STATUS
    }
    ATTENDANCE {
        autonumber Attendance_ID
        date Date_field
        picklist STATUS
        formula Present_Flag
    }
```

## UI & Report Wireframe

```text
+----------------------------------------------------------------------------+
| Student Management System — Attendance & Analytics                         |
+----------------------------------------------------------------------------+
| [ Student Registration ]   [ Faculty Directory ]   [ Mark Attendance ]     |
+----------------------------------------------------------------------------+
| Attendance Pivot Summary                                                   |
|   Student          | Dept | Present | Total | Attendance %                 |
|   -----------------|------|---------|-------|-------------                 |
|   Aarav Sharma     | CSE  | 22      | 24    | 91.67%                       |
|   Priya Nair       | ECE  | 20      | 24    | 83.33%                       |
+----------------------------------------------------------------------------+
| Print Template: A4 Attendance Slip (REPORT1)                               |
+----------------------------------------------------------------------------+
```

## Screenshots

<img width="1920" height="1032" alt="Application Dashboard View" src="https://github.com/user-attachments/assets/4e65c865-865d-4c4c-add1-11e97b61364a" />
<img width="1920" height="1032" alt="Attendance Form & Tracking" src="https://github.com/user-attachments/assets/9aa342cf-8f03-479f-b9c9-5e3730aa2b70" />
<img width="1920" height="1032" alt="Pivot Attendance Report" src="https://github.com/user-attachments/assets/698b2e2a-8d25-42be-9399-1d2b97e3ac57" />
<img width="1920" height="1032" alt="Student & Faculty Records" src="https://github.com/user-attachments/assets/429a011d-c445-4225-b3a2-c5f310ed3639" />

## Repository Structure

```text
zoho-student-management-system/
├── Student_Management_System-production.ds # Zoho Creator Deluge application export
├── README.md                               # Documentation, ER diagram, and UI preview
├── .gitignore                              # Python and cache ignores
├── scripts/
│   └── validate_deluge.py                  # Offline Deluge .ds structure & formula validator
└── tests/
    └── test_deluge_schema.py               # Pytest unit tests
```

## Setup & Usage

1. Import `Student_Management_System-production.ds` into your Zoho Creator workspace (Development/Stage).
2. To validate the Deluge export locally before importing:

```bash
python scripts/validate_deluge.py --input Student_Management_System-production.ds
```

## Testing

```bash
python -m py_compile scripts/validate_deluge.py tests/test_deluge_schema.py
python -m pytest -v
```
