# ⚡ CareerPulse - Full-Stack Job Portal Application

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/hemanthc29/Job-Portal-Application)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

A modern, production-grade **Full-Stack Job Portal Application** designed to connect ambitious job seekers with top tech employers. Built with a responsive **Glassmorphic Dark UI design**, Django REST backend architecture, and custom local storage state synchronization.

---

## 📖 Project Description

**CareerPulse** streamlines the entire hiring ecosystem for candidates, employers, and platform administrators through dedicated portals and features:

- 👨‍💻 **Candidate Portal**: Search openings, filter by location or job type, track live application statuses, and manage interview schedules.
- 🏢 **Employer Portal**: Post new job listings, review applicant submissions, manage candidate status pipelines, and schedule interviews.
- ⚙️ **Admin Dashboard**: System-wide analytics monitoring total job postings, candidate applications, interview conversion rates, and user records.
- 🎨 **Modern Aesthetics**: Built with high-performance CSS glassmorphic cards, smooth micro-interactions, responsive navigation, and intuitive user flows.

---

## 📸 Application Screenshots & Complete Visual Gallery

Here is a look at all core pages and interfaces across the **CareerPulse Job Portal**:

### 1. 🏠 Home Page & Landing Overview (`index.html`)
> Sleek dark interface highlighting featured job metrics, search filters, call-to-actions, and quick navigation.
![Home Landing Page](./Frontend/images/hero_bg.png)

---

### 2. 🔐 Authentication Portal - Login & Register (`login.html` & `register.html`)
> Glassmorphic login and candidate/employer account registration modals with validation and security badges.
![Authentication Portal](./Frontend/images/auth_bg.png)

---

### 3. 🔍 Job Directory & Filter Engine (`jobs.html` & `apply.html`)
> Interactive search directory supporting instant keyword filters, salary indicators, location tagging, and quick application submission.
![Job Search Directory](./Frontend/images/jobs_bg.png)

---

### 4. 📋 Applications Tracking Pipeline (`applications.html`)
> Real-time applicant status pipeline featuring resume attachments, stage indicators (`Applied`, `Under Review`, `Shortlisted`, `Scheduled`), and actions.
![Applications Pipeline](./Frontend/images/applications_bg.png)

---

### 5. 📅 Interview Scheduler & Calendar (`interviews.html`)
> Visual schedule manager displaying candidate interview slots, timing badges, online meeting links, and interviewer details.
![Interview Scheduler](./Frontend/images/interviews_bg.png)

---

### 6. 📊 Candidate & Employer Dashboards (`candidate_dashboard.html` & `employer_dashboard.html`)
> Personal candidate and HR employer hubs with active posting statistics, application counters, and quick actions.
![Dashboard Overview](./Frontend/images/dashboard_bg.png)

---

### 7. 🏢 Company Directory & Hiring Partners (`companies_bg.png`)
> Detailed employer showcases displaying HR contact info, open job counts, locations, and industry sectors.
![Company Profiles](./Frontend/images/companies_bg.png)

---

### 8. ⚙️ System Administration Control Panel (`admin_dashboard.html`)
> Central administrative control panel with key metrics, application placement analytics, database records, and system logs.
![Admin Dashboard](./Frontend/images/admin_bg.png)

---

### 9. 🚀 Social & Platform Preview Banner (`lkdn pic.png`)
> Full-featured overview showcasing end-to-end recruitment workflows and candidate tracking.
![CareerPulse Banner](./lkdn%20pic.png)

---

## 📂 Repository Structure

```text
Job-Portal-Application/
├── README.md                          # Comprehensive documentation & API specs
├── manage.py                          # Django management CLI wrapper
├── lkdn pic.png                       # Platform preview screenshot banner
│
├── Backend/                           # Django REST API Backend
│   ├── models.py                      # ORM Data Schemas (Candidate, Employer, Job, Application, Interview)
│   ├── views.py                       # REST API Handlers & Function-Based Views (20 Endpoints)
│   ├── urls.py                        # Endpoint Routing Specifications
│   ├── db.py                          # Database Layer Wrappers
│   ├── settings.py                    # Django Configurations, CORS Policy & Apps
│   ├── wsgi.py                        # WSGI Application Gateway Interface
│   └── db.sqlite3                     # SQLite Database Storage Engine
│
└── Frontend/                          # Glassmorphic Web Client
    ├── index.html                     # Main Portal Landing Page
    ├── login.html                     # Candidate & Employer Login Interface
    ├── register.html                  # Account Registration Portal
    ├── jobs.html                      # Interactive Job Directory & Filter Page
    ├── applications.html              # Candidate Application Pipeline Tracking
    ├── interviews.html                # Visual Interview Calendar & Manager
    ├── candidate_dashboard.html       # Candidate Personal Workspace
    ├── employer_dashboard.html        # Employer Job Management Dashboard
    ├── admin_dashboard.html           # System Administration & Metric Hub
    ├── apply.html                     # Dynamic Job Application Form
    ├── style.css                      # Modern CSS Glassmorphic Styling System
    ├── script.js                      # Client-side API Fetch & UI Interactivity Logic
    └── images/                        # Visual Assets & Screenshots Gallery
        ├── hero_bg.png                # Home / Landing Page Screenshot
        ├── auth_bg.png                # Login & Registration Screenshot
        ├── jobs_bg.png                # Job Discovery Page Screenshot
        ├── applications_bg.png        # Application Pipeline Screenshot
        ├── interviews_bg.png          # Interview Scheduler Screenshot
        ├── dashboard_bg.png           # Candidate/Employer Dashboard Screenshot
        ├── companies_bg.png           # Company Directory Screenshot
        └── admin_bg.png               # System Admin Control Panel Screenshot
```

---

## 💻 Source Code Architecture & Snippets

### 1. Database ORM Schemas (`Backend/models.py`)
> The backend defines 5 core relational models to handle Candidates, Employers, Jobs, Applications, and Interviews.

```python
# Backend/models.py
from django.db import models

class Job(models.Model):
    job_id = models.IntegerField(primary_key=True)
    job_title = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    job_type = models.CharField(max_length=50) # Full Time, Part Time, Remote, Internship
    experience_required = models.IntegerField(default=0)
    salary = models.IntegerField(default=0)
    last_date = models.CharField(max_length=50)

    def to_dict(self):
        return {
            "job_id": self.job_id,
            "job_title": self.job_title,
            "company_name": self.company_name,
            "location": self.location,
            "job_type": self.job_type,
            "experience_required": self.experience_required,
            "salary": self.salary,
            "last_date": str(self.last_date),
        }
```

---

### 2. REST Controller Logic (`Backend/views.py`)
> Function-based views handle JSON parsing, database persistence, and formatted HTTP responses.

```python
# Backend/views.py
@csrf_exempt
@require_http_methods(["POST"])
def add_job(request):
    data = parse_json(request)
    jid = data.get("job_id")
    if not jid:
        last = Job.objects.order_by("-job_id").first()
        jid = (last.job_id + 1) if last else 301

    job, created = Job.objects.update_or_create(
        job_id=jid,
        defaults={
            "job_title": data.get("job_title", ""),
            "company_name": data.get("company_name", ""),
            "location": data.get("location", ""),
            "job_type": data.get("job_type", "Full Time"),
            "experience_required": int(data.get("experience_required", 0)),
            "salary": int(data.get("salary", 0)),
            "last_date": data.get("last_date", ""),
        }
    )
    return JsonResponse({"status": "success", "message": "Job saved successfully", "job": job.to_dict()}, status=201)
```

---

### 3. Client API Asynchronous Handlers (`Frontend/script.js`)
> Client JavaScript fetches data asynchronously from the Django backend API and dynamically populates the UI DOM.

```javascript
// Frontend/script.js
async function fetchJobs() {
    try {
        const response = await fetch(`${API_BASE_URL}/jobs/`);
        const jobs = await response.json();
        renderJobListings(jobs);
    } catch (error) {
        console.error("Error loading job listings:", error);
    }
}
```

---

## 📡 REST API Reference

The Django backend exposes 20 key REST endpoints:

### 1. Candidate Management
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/candidates/add/` | Create or update candidate profile |
| `GET` | `/candidates/` | Retrieve list of all candidates |
| `PUT` | `/candidates/update/<id>/` | Modify existing candidate record by ID |
| `DELETE` | `/candidates/delete/<id>/` | Delete candidate profile by ID |

### 2. Employer Management
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/employers/add/` | Register or update employer profile |
| `GET` | `/employers/` | List all active employers |
| `PUT` | `/employers/update/<id>/` | Edit employer company information |
| `DELETE` | `/employers/delete/<id>/` | Remove employer record |

### 3. Job Posting Management
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/jobs/add/` | Create or update job post |
| `GET` | `/jobs/` | Fetch all open job listings |
| `PUT` | `/jobs/update/<id>/` | Update job parameters/requirements |
| `DELETE` | `/jobs/delete/<id>/` | Remove job vacancy |

### 4. Job Applications Pipeline
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/applications/add/` | Submit job application |
| `GET` | `/applications/` | Retrieve submitted job applications |
| `PUT` | `/applications/update/<id>/` | Update application status (`Applied`, `Under Review`, `Shortlisted`, `Rejected`) |
| `DELETE` | `/applications/delete/<id>/` | Delete job application |

### 5. Interview Scheduler
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/interviews/add/` | Schedule new candidate interview |
| `GET` | `/interviews/` | Get scheduled interviews |
| `PUT` | `/interviews/update/<id>/` | Reschedule or edit interview details |
| `DELETE` | `/interviews/delete/<id>/` | Cancel interview |

### 6. System Utility
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/seed/` | Seed database with initial sample candidate, employer, job, and interview data |

---

## 🚀 Installation & Running Guide

### Prerequisites
- Python 3.10+ installed
- Web Browser (Chrome, Firefox, Edge, Safari)

### 1. Launch Django REST API Backend
```bash
# Navigate to project root directory
cd "Job Portal Application"

# Run migrations (if needed)
python manage.py migrate

# Start Django Development Server on port 8000
python manage.py runserver 8000
```
*The backend API server will be available at `http://127.0.0.1:8000/`.*

### 2. Launch Glassmorphic Frontend Client
You can open `Frontend/index.html` directly in your web browser, or launch via Python web server:
```bash
# Navigate to Frontend folder
cd Frontend

# Start static HTTP server on port 3000
python -m http.server 3000
```
Open **`http://localhost:3000/`** in your browser to view the application.

---

## ✨ Key Features & Highlights

1. **Glassmorphic UI Design System**: Custom Dark mode styling built with modern backdrop blur filters, glowing borders, vibrant badge indicators, and responsive grid layouts.
2. **5 End-to-End Functional Modules**: Complete tracking for Candidates, Employers, Jobs, Applications, and Interviews.
3. **Advanced Filtering & Search Engine**: Real-time filtering by role title, location, skill parameters, job type, and salary caps.
4. **Comprehensive Data Seeding Route**: Built-in `/seed/` API route allowing instant DB initialization with demo candidates, companies, and vacancies.
5. **Full REST Compatibility**: Native JSON payload serialization and CORS integration enabling seamless API coupling.
