# Student Management System

A comprehensive Django-based web application for managing student information, attendance tracking, and academic performance records.

## 📋 Overview

The Student Management System is designed to streamline educational institution operations by providing tools to manage student records, track attendance, and maintain academic marks. It features user authentication, real-time dashboards, and intuitive interfaces for administrators and staff.

## ✨ Key Features

### 📚 Student Management
- **Add/Edit/Delete Students**: Manage complete student profiles with roll number, contact info, and photos
- **Student Search**: Quick search by name, roll number, or department
- **Student Profiles**: Detailed view with attendance history and marks
- **Photo Upload**: Support for student profile pictures

### 📍 Attendance Tracking
- **Daily Attendance**: Mark attendance for all students with date selection
- **Attendance History**: View historical attendance records per student
- **Attendance Statistics**: Calculate attendance percentage for each student
- **Update/Modify**: Edit previous attendance records as needed

### 📊 Academic Records
- **Mark Management**: Add and track exam marks by subject
- **Grade Calculation**: Automatic grade calculation with percentage
- **Performance Tracking**: View all marks for individual students
- **Grade System**: A+ to F grading scale

### 📈 Dashboard
- **Overview Statistics**: Total students, present/absent count for the day
- **Department Analytics**: Student distribution across departments
- **Recent Enrollments**: View newly enrolled students
- **Quick Access**: Navigate to all main features from one place

### 🔐 Authentication
- **User Login**: Secure authentication for staff and administrators
- **Session Management**: Secure logout and session handling
- **Login Required**: Protected routes ensuring only authorized access

## 🏗️ Project Structure

```
student-management/
├── student_management/          # Django project settings
│   ├── settings.py             # Project configuration
│   ├── urls.py                 # Main URL router
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
├── students/                    # Main Django app
│   ├── models.py               # Database models
│   ├── views.py                # View logic (CRUD operations)
│   ├── forms.py                # Django forms
│   ├── urls.py                 # App URL routes
│   ├── admin.py                # Django admin configuration
│   └── migrations/             # Database migrations
├── templates/                   # HTML templates
│   ├── base.html               # Base template
│   ├── login.html              # Login page
│   ├── dashboard.html          # Dashboard page
│   └── students/               # Student-related templates
│       ├── student_list.html
│       ├── student_detail.html
│       ├── student_form.html
│       ├── attendance.html
│       ├── marks.html
│       └── mark_form.html
├── staticfiles/                # Static assets (CSS, JS, images)
├── requirements.txt            # Python dependencies
├── manage.py                   # Django management script
├── Procfile                    # Heroku deployment config
└── runtime.txt                 # Python version specification
```

## 📊 Database Models

### Student Model
- **Fields**: roll_number, name, email, phone, gender, department, date_of_birth, address, photo, enrolled_date
- **Unique Constraints**: roll_number and email are unique
- **Auto Fields**: enrolled_date is set automatically

### Attendance Model
- **Fields**: student (FK), date, status (Present/Absent)
- **Relationships**: Many-to-one with Student
- **Constraints**: One attendance record per student per day (unique_together)

### Mark Model
- **Fields**: student (FK), subject, marks_obtained, total_marks, exam_date
- **Methods**: percentage(), grade() - Calculate marks percentage and grade
- **Relationships**: Many-to-one with Student

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 6.0.4
- PostgreSQL (or SQLite for development)
- pip (Python package manager)

### Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Punithlight/student-management.git
   cd student-management
   ```

2. **Create a Virtual Environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Database**
   - Update `student_management/settings.py` with your database credentials
   - Or use environment variables for database URL

5. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create Superuser (Admin Account)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect Static Files** (for production)
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

   Access the application at `http://localhost:8000`

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Django | 6.0.4 | Web framework |
| gunicorn | 25.3.0 | Production WSGI server |
| psycopg2-binary | 2.9.12 | PostgreSQL adapter |
| Pillow | 12.2.0 | Image processing |
| dj-database-url | 3.1.2 | Database URL parsing |
| whitenoise | 6.12.0 | Static file serving |
| asgiref | 3.11.1 | ASGI utilities |

See `requirements.txt` for complete list.

## 📝 Usage

### Login
1. Navigate to the login page
2. Enter your credentials (created via `createsuperuser`)
3. Click "Login" to access the dashboard

### Adding Students
1. Click "Add Student" from the dashboard or navigation menu
2. Fill in student details (roll number, name, email, phone, etc.)
3. Upload a photo (optional)
4. Click "Save" to add the student

### Marking Attendance
1. Go to "Attendance" section
2. Select the date for which to mark attendance
3. Check the checkbox for "Present" students
4. Click "Save Attendance"

### Recording Marks
1. Navigate to "Marks" section
2. Select a student from the dropdown
3. Click "Add Mark" for that student
4. Enter subject, marks obtained, total marks, and exam date
5. Click "Save"

### Viewing Reports
- Visit the dashboard for overview statistics
- Click on a student to view their detailed profile with attendance and marks
- Use search functionality to quickly find students

## 🔧 Configuration

### Environment Variables
```env
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Settings (student_management/settings.py)
- **DEBUG**: Set to False in production
- **ALLOWED_HOSTS**: Configure for your domain
- **DATABASES**: Update with your database connection
- **INSTALLED_APPS**: Includes Django apps and students app

## 🌐 Deployment

### Heroku Deployment
The project includes `Procfile` and `runtime.txt` for Heroku deployment.

1. **Create Heroku App**
   ```bash
   heroku create app-name
   ```

2. **Add PostgreSQL Database**
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

3. **Set Environment Variables**
   ```bash
   heroku config:set DEBUG=False SECRET_KEY=your-key
   ```

4. **Deploy**
   ```bash
   git push heroku main
   ```

5. **Run Migrations**
   ```bash
   heroku run python manage.py migrate
   ```

6. **Create Superuser**
   ```bash
   heroku run python manage.py createsuperuser
   ```

## 🔐 Security Notes

- **DEBUG Mode**: Always set `DEBUG=False` in production
- **Secret Key**: Use a strong, unique SECRET_KEY for production
- **ALLOWED_HOSTS**: Configure specific domains for your deployment
- **CSRF Protection**: Enabled by default in Django
- **Password Hashing**: Django automatically hashes user passwords
- **Database**: Use environment variables for sensitive database credentials

## 📄 API Routes

### Authentication
- `GET/POST /accounts/login` - User login
- `GET /accounts/logout` - User logout

### Students
- `GET /students/list` - List all students
- `GET /students/<id>` - View student details
- `GET/POST /students/add` - Add new student
- `GET/POST /students/<id>/edit` - Edit student
- `POST /students/<id>/delete` - Delete student

### Attendance
- `GET/POST /attendance/` - View and mark attendance

### Marks
- `GET /marks/` - View marks
- `GET/POST /marks/<student_id>/add` - Add marks for student
- `POST /marks/<id>/delete` - Delete mark

## 🐛 Troubleshooting

**Common Issues:**

1. **Database Connection Error**
   - Verify database is running
   - Check DATABASE_URL in environment variables
   - Ensure psycopg2 is installed for PostgreSQL

2. **Static Files Not Loading**
   - Run `python manage.py collectstatic`
   - Check STATIC_URL and STATIC_ROOT settings
   - Ensure WhiteNoise middleware is configured

3. **Migration Errors**
   - Delete migration files and run `python manage.py makemigrations`
   - Clear database and run all migrations fresh

4. **Login Issues**
   - Ensure superuser is created: `python manage.py createsuperuser`
   - Check DATABASE_URL and database is accessible

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Forms Guide](https://docs.djangoproject.com/en/6.0/topics/forms/)
- [Django Models Guide](https://docs.djangoproject.com/en/6.0/topics/db/models/)

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

**Punithlight** - [GitHub Profile](https://github.com/Punithlight)

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

---

**Last Updated**: 2026-07-14

For questions or support, please open an issue in the repository.
