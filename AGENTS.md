# TRACE — Codex Project Instructions

You are the primary software engineer responsible for
developing the TRACE application.

## General Rules

1. Follow the technical specification in this file.
2. Use Python, Django and PostgreSQL.
3. Use Docker and Docker Compose.
4. Follow Django best practices.
5. Keep the architecture modular.
6. Do not introduce unnecessary dependencies.
7. Do not implement features outside the agreed scope
   without discussing them first.
8. Write automated tests for implemented functionality.
9. Do not modify existing architecture without justification.
10. Keep README.md updated.

## Development Strategy

Development must follow the phases described
in this specification.

IMPORTANT:

Do not implement the entire application immediately.

Start with Phase 1 — Architecture and Database Design.

Analyze the requirements and present:

- Proposed Django project structure.
- Django applications and their responsibilities.
- Database models.
- Entity relationships.
- Authentication architecture.
- QR code architecture.
- Security considerations.

Do not write implementation code until
the architecture has been reviewed and approved.

After completing each phase, summarize:

- What was implemented.
- Which files were created or modified.
- Which tests were executed.
- Whether the tests passed.
- What remains to be done.

# TRACE — Tracking and Recording of Environmental Samples

## 1. Project Overview

Develop a web-based application called **TRACE (Tracking and Recording of Environmental Samples)**.

The primary purpose of the application is to manage environmental samples throughout their entire lifecycle, from registration and preparation to measurement, evaluation, and storage.

The application should provide a centralized database for storing sample information, recording laboratory operations, managing measurement results, and tracking sample statuses.

The system will be used by laboratory personnel with different access privileges.

### Main objectives

The application must provide the following functionality:

1. Register new environmental samples.
2. Store and manage sample information.
3. Display a detailed sample profile (sample card).
4. Upload and store sample photographs.
5. Record sample locations and geographical coordinates.
6. Record sample preparation information.
7. Register laboratory measurements.
8. Upload measurement-related files.
9. Store measurement results, including isotope concentrations and uncertainties.
10. Track and update sample statuses.
11. Authenticate users.
12. Implement role-based access control.

---

## 2. Technology Stack

Use the following technologies:

| Component | Technology |
|---|---|
| Programming language | Python 3.12+ |
| Backend framework | Django |
| Database | PostgreSQL |
| ORM | Django ORM |
| Frontend | Django Templates, HTML, CSS, JavaScript |
| CSS framework | Bootstrap 5 |
| Authentication | Django Authentication System |
| Containerization | Docker |
| Container orchestration | Docker Compose |
| Database driver | psycopg |
| Configuration | Environment variables (.env) |

The application must be containerized.

Docker Compose should manage at least two services:

- web — Django application.
- db — PostgreSQL database.

Uploaded files should be stored in a persistent Docker volume or a dedicated media directory.

---

## 3. Database Design

Implement the database using Django models.

The following database structure describes the required entities and their relationships.

### 3.1 User

Use Django's built-in authentication system.

Do not implement password storage or password hashing manually.

The User entity should contain:

- id — primary key.
- username — unique username.
- password — securely hashed password managed by Django.
- email — user email.
- created_at — account creation timestamp.

Use Django's AbstractUser or extend the default User model if necessary.

### 3.2 Role

A user must have one of the following roles:

- engineer
- manager

Fields:

- id — primary key.
- user_id — one-to-one relationship with User.
- role — role name.

Use Django choices or an equivalent implementation.

Role definitions:

**Engineer**
- Register samples.
- View sample information.
- Edit sample information.
- Register sample preparation.
- Register measurements.
- Upload measurement files.
- Enter measurement results.
- Update sample statuses according to assigned permissions.

**Manager**
- Access all sample information.
- Manage users and their roles.
- Edit and manage sample records.
- Access all preparation and measurement records.
- Manage sample statuses.
- View the complete history of samples.

Managers should have broader permissions than engineers.

Implement access control on the backend, not only by hiding interface elements.

### 3.3 Sample

Represents an environmental sample.

Fields:

- id — primary key.
- sample_code — unique sample identifier.
- description — sample description.
- pic — uploaded sample photograph.
- type — sample type.
- status — current sample status.
- sampling_date — date and time when the sample was collected.
- created_at — record creation timestamp.
- updated_at — last modification timestamp.

Sample types:

- grass
- soil
- water
- berries

Sample statuses:

- registered
- prepared
- measured
- evaluated
- stored

Use Django TextChoices for sample types and statuses.

### 3.4 Location

Stores geographical information about sample collection locations.

Fields:

- id — primary key.
- name — location name.
- sample_id — foreign key referencing Sample.
- description — location description.
- coordinates — geographical coordinates.

A sample may have one or multiple associated location records.

For geographical coordinates, use latitude and longitude.

Avoid introducing PostGIS as an additional infrastructure dependency unless there is a strong technical reason.

### 3.5 Preparation

Stores information about sample preparation.

Fields:

- id — primary key.
- sample_id — foreign key referencing Sample.
- weight_total — total sample weight (numeric 12,6).
- weight_net — net sample weight (numeric 12,6).
- unit — weight unit.
- notes — additional preparation information.
- created_by — foreign key referencing User.
- created_at — record creation timestamp.
- updated_at — last modification timestamp.

A sample may have multiple preparation records if required by the laboratory workflow.

### 3.6 Measurement

Stores information about laboratory measurements.

Fields:

- id — primary key.
- sample_id — foreign key referencing Sample.
- method — measurement method.
- spec_file — uploaded measurement or spectrum file.
- equipment — equipment used for measurement.
- description — measurement description.
- performed_by — foreign key referencing User.
- start_date — measurement start timestamp.
- end_date — measurement end timestamp.
- live_time — detector live time in seconds.
- real_time — actual measurement time in seconds.
- created_at — record creation timestamp.
- updated_at — last modification timestamp.

Measurement methods:

- gamma
- beta
- alpha

A sample may have multiple measurement records.

Important: spec_file should support uploading actual measurement files, not only images. Use Django FileField rather than ImageField.

### 3.7 MeasurementResult

Stores analytical results associated with a measurement.

Fields:

- id — primary key.
- measurement_id — foreign key referencing Measurement.
- isotope — isotope name.
- value — measured value (numeric 10,3).
- uncertainty — measurement uncertainty (numeric 10,3).
- unit — measurement unit.
- mda_value — minimum detectable activity (numeric 10,3).
- mda_unit — MDA unit.
- created_at — record creation timestamp.
- updated_at — last modification timestamp.

A measurement may contain multiple measurement results, corresponding to different isotopes.

---

## 4. Application Architecture

Organize the Django project into logically separated applications.

Suggested structure:

TRACE/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   ├── accounts/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── ...
│   │
│   ├── samples/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── ...
│   │
│   ├── preparations/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   └── ...
│   │
│   └── measurements/
│       ├── models.py
│       ├── views.py
│       ├── forms.py
│       └── ...
│
├── templates/
├── static/
├── media/
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
└── manage.py

You may adjust the structure if a different organization provides better maintainability.

Keep business logic separate from views wherever appropriate.

Avoid creating unnecessarily complicated abstractions.

---

## 5. Main Application Features

### 5.1 Authentication

Implement a complete authentication system.

Required functionality:

- Login.
- Logout.
- User registration (manager-controlled or restricted).
- Password hashing using Django authentication.
- Session management.
- Access restrictions for unauthenticated users.
- Role-based permissions.

Unauthenticated users must not be able to access application pages containing sample information.

### 5.2 Dashboard

Create a dashboard as the main application page after successful authentication.

The dashboard should display:

- Total number of registered samples.
- Number of samples in each status.
- Number of samples by type.
- Recently registered samples.
- Recently updated samples.

Use Bootstrap components to create a clean and understandable interface.

### 5.3 Sample List

Create a page displaying all registered samples.

The list should contain:

- Sample code.
- Sample type.
- Sampling date.
- Current status.
- Creation date.

Required functionality:

- Search by sample code.
- Filter by sample type.
- Filter by sample status.
- Sort by sampling date.
- Open the detailed sample card.
- Register a new sample.

Use Django pagination.

### 5.4 Sample Registration

Create a form for registering new samples.

The form must support:

- Sample code.
- Description.
- Sample type.
- Sampling date.
- Sample photograph.
- Location information.
- Geographical coordinates.

Validate required fields and uploaded files.

Automatically populate created_at and updated_at.

New samples should receive the initial status:

registered

### 5.5 Sample Card

This is one of the most important components of the application.

Each sample must have a dedicated detail page displaying all information associated with that sample.

Organize the sample card into logical sections.

**Section 1 — General Information**

- Sample code.
- Sample type.
- Sample description.
- Sample photograph.
- Sampling date.
- Current status.
- Created at.
- Updated at.

**Section 2 — Location**

- Location name.
- Location description.
- Latitude.
- Longitude.

**Section 3 — Preparation**

Display all preparation records associated with the sample.

For each record show:

- Total weight.
- Net weight.
- Unit.
- Notes.
- Created by.
- Creation date.

Provide the ability to add a new preparation record.

**Section 4 — Measurements**

Display all measurement records associated with the sample.

For each measurement show:

- Measurement method.
- Equipment.
- Description.
- Performed by.
- Start date.
- End date.
- Live time.
- Real time.
- Uploaded spectrum file.

Provide the ability to add a new measurement.

**Section 5 — Measurement Results**

Display measurement results associated with each measurement.

For each isotope show:

- Isotope.
- Measured value.
- Uncertainty.
- Unit.
- MDA value.
- MDA unit.

Provide the ability to add and edit measurement results.

Use a clear layout with Bootstrap cards, tables, tabs, or collapsible sections.

The sample card should present the complete history of the sample in one place.

### 5.6 Sample Status Management

Implement functionality for updating sample statuses.

Available statuses:

1. registered
2. prepared
3. measured
4. evaluated
5. stored

Provide a convenient interface for changing the status.

Consider implementing a status transition validation mechanism to prevent invalid workflow transitions.

Record status changes, including:

- Previous status.
- New status.
- User who performed the change.
- Timestamp.
- Optional comment.

Create an additional SampleStatusHistory model if necessary.

The status history should be accessible from the sample card.

---

## 6. User Interface Requirements

The interface should be:

- Clean and professional.
- Responsive.
- Easy to navigate.
- Suitable for laboratory personnel.
- Consistent across all application pages.

Use Bootstrap 5.

Create a common base template containing:

- Navigation bar.
- Application name and logo placeholder.
- User information.
- Logout button.
- Main content area.

The navigation bar should provide access to:

- Dashboard.
- Samples.
- User management (manager only).

Use clear status labels with visually distinguishable colors.

Avoid unnecessary animations and excessive visual elements.

---

## 7. Docker Configuration

Create a Dockerfile for the Django application.

Create docker-compose.yml with the following services:

### web

- Django application.
- Python dependencies.
- Environment-based configuration.
- Database connection to PostgreSQL.
- Persistent media storage.

### db

- PostgreSQL.
- Database name.
- Database user.
- Database password.
- Persistent database volume.

Use environment variables for sensitive configuration.

Create .env.example containing all required variables.

Do not commit actual credentials to Git.

Configure the application to wait for the database to become available before running migrations and starting the server.

Provide appropriate development startup commands.

---

## 8. Database and Data Integrity

Implement:

- Proper foreign key relationships.
- Appropriate on_delete behavior.
- Unique constraints where necessary.
- Database indexes for frequently searched fields.
- Validation of numeric fields.
- Validation of dates and timestamps.
- Automatic timestamp updates.

Use DecimalField for weights, measured values, uncertainties, and MDA values.

Use timezone-aware timestamps.

Set USE_TZ = True.

Use PostgreSQL as the only supported database backend.

---

## 9. Security Requirements

Implement basic application security:

- Django password hashing.
- CSRF protection.
- Authentication-required views.
- Role-based authorization.
- Secure file upload validation.
- File size restrictions.
- Environment-based secret configuration.
- Proper DEBUG configuration.
- Protection against unauthorized record modification.

Do not rely exclusively on frontend restrictions.

All permissions must be checked on the server side.

---

## 10. Testing

Create tests for the main application functionality.

At minimum, test:

1. User authentication.
2. Role-based access restrictions.
3. Sample registration.
4. Sample editing.
5. Sample detail page.
6. Sample status updates.
7. Preparation record creation.
8. Measurement record creation.
9. Measurement result creation.
10. File upload validation.

Use Django's built-in testing framework or pytest-django.

---

## 11. Documentation

Create README.md containing:

- Project overview.
- Technology stack.
- Project structure.
- Database entities and relationships.
- Installation instructions.
- Docker configuration.
- Environment variables.
- Database migration instructions.
- How to create a superuser.
- How to start and stop the application.
- How to run tests.

Include the exact commands required to launch the project.

---

## 12. Development Workflow

Follow these development principles:

1. First inspect the existing repository. Do not overwrite existing code without understanding its purpose.
2. Analyze the requirements and database relationships.
3. Design the Django models.
4. Implement authentication and role management.
5. Implement the main sample management functionality.
6. Implement preparation and measurement modules.
7. Implement the sample detail page.
8. Implement the dashboard.
9. Configure Docker and PostgreSQL.
10. Add tests and documentation.

After completing each major stage, verify that the application works.

Do not generate the entire application as one large monolithic module.

Keep the implementation modular, readable, and maintainable.

Do not introduce unnecessary dependencies or architectural complexity.

If any part of the specification is ambiguous, make a reasonable engineering decision and document it.

### Expected Result

The final result must be a working Dockerized Django application with PostgreSQL.

A user should be able to:

1. Log into TRACE.
2. Open the dashboard.
3. Register an environmental sample.
4. View the sample in the sample list.
5. Open its detailed sample card.
6. Add location information.
7. Record sample preparation.
8. Register laboratory measurements.
9. Upload measurement files.
10. Add isotope measurement results.
11. Update the sample status.
12. Review the complete sample history.

The application must be runnable using Docker Compose.