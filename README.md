# Hair Salon Appointment Management System 💈

## Project Overview 

This project is a comprehensive appointment management system for a hair salon. It allows for efficient appointment scheduling, management of clients, staff, services, reports, and provides administrative panel for user management.

## Notable Features and Implementation Details 💡

Here are some specific aspects of the project we're particularly proud of and would like to highlight:

* **Robust API Implementation:** We've not only developed a comprehensive RESTful API that allows for interaction with **appointments** and **users**, but **reports** as well.
* **Extensive validation for creating an appointment:** Scenarios such as appointments overlapping for either client or staff, clients not found, and more are handled when attempting to create a new appointment.
* **Integrated Web and API Functionality:** We've successfully integrated both a user-friendly web interface and a powerful API, demonstrating our full-stack development capabilities.
* **Secure Image Handling:** Implemented robust image sanitation techniques for user profile pictures to prevent the upload and storage of potentially malicious files, ensuring system security and user safety.
* **Client-Side Sorting and Filtering:** Utilized JavaScript to implement dynamic sorting and filtering capabilities for appointment data displayed in tables, to reduce server load and provide a responsive user interface.
* **Automated calculation of appointment duration:** Based on added or deleted services, appointment duration gets update live without needing to refresh/ re-upload appointment.
* **Confirmation pages:** We've added confirmation pages for every major (deleting) action to avoid potential client errors or slip-ups.


## Key Features of project 🔐

* **User Management:**
    * Different user roles: Clients, Staff, Appointment Administrators, Member Administrators, Super Administrators.
    * Secure user registration and login (both web interface and API).
    * Profile management for users, including updating personal details.
    * Administrative tools for creating, modifying, and deleting user accounts.
    * User warning/blocking/unblocking functionality.
* **Appointment Management:**
    * Clients can view, book, reschedule, and delete appointments.
    * Staff can view their schedules and manage their appointments.
    * Administrators can create, modify, and delete appointments.
    * Appointment status tracking (approved, pending, closed, and cancelled).
* **Service Management:**
    * Clients, Staff and Administrators can add services to appointments or delete them.
    * Clear categorization and display of services.
* **Reports Management:**
    * Storing, updating and deleting reports for a given appointment, by both client and staff.
    * Administrative tools for viewing and updating reports.
* **API for External Access (and Internal Use):**
    * A well-documented RESTful API allows interaction with the system.
    * Functionality for user authentication (JWT-based).
    * Endpoints for managing users, appointments, and reports via the API.
* **Security:**
    * Secure password hashing for user accounts.
    * Protection of API endpoints using JWT authentication.
    * Role-based access control to ensure users can only access appropriate features.
* **Administration**
    * Different types of user admins, each in charge of a specific element.
    * Extensive logging of Admin actions. Accessible only from admin panel.


## Technologies Used 🛠️

* Python
* Flask
* PostgreSQL
* Flask-Login
* Flask-JWT-Extended
* Flask-Caching
* FLask-WTF
* psycopg2
* pillow
* python-magic
* HTML (Jinja)
* CSS
* JavaScript
