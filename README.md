# Indeed Job Portal Clone (Django)

A web application built using Django that functions as a job portal, allowing employers to post job listings and employees (job seekers) to apply for them.

## Features

* **Employer Accounts:** Employers can register, log in, create company profiles, and post job listings.
* **Employee (Job Seeker) Accounts:** Individuals can register, upload their resumes, and build profiles.
* **Job Listings:** A board for browsing available jobs with details such as title, company, location, salary, and description.
* **Job Applications:** Job seekers can apply to jobs by submitting a cover letter along with their resume.
* **Admin Approval:** An admin interface for approving jobs before they become visible on the platform.

## Tech Stack

* **Backend Framework:** Django (Python)
* **Database:** SQLite (default for development)
* **Frontend:** HTML, CSS templates

## Setup Instructions

1. Ensure you have Python installed.
2. Install the necessary dependencies (like Django).
   ```bash
   pip install django
   ```
3. Navigate to the project directory:
   ```bash
   cd indeed
   ```
4. Run database migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Create a superuser to access the admin panel:
   ```bash
   python manage.py createsuperuser
   ```
6. Run the development server:
   ```bash
   python manage.py runserver
   ```
7. Open your browser and go to `http://127.0.0.1:8000/`. To access the admin panel, go to `http://127.0.0.1:8000/admin/`.

## App Structure

The main application logic is contained within the `app/` folder.
* `models.py`: Defines the database schema (`employer`, `Job`, `employe`, `Application`).
* `views.py`: Handles HTTP requests and business logic.
* `urls.py`: URL routing for the application.
