# AI-Powered Job Portal

## 📌 Project Overview

AI-Powered Job Portal is a web application built using Django and MySQL that connects Recruiters and Job Seekers. The platform provides AI-based resume skill extraction, resume-job matching, and applicant ranking features.

---

## 🚀 Features

### Recruiter Module

* Recruiter Registration & Login
* Create Job Posts
* Edit Job Posts
* Delete Job Posts
* View Applicants
* Download Applicant Resumes
* AI-Based Candidate Ranking

### Job Seeker Module

* Job Seeker Registration & Login
* Upload Resume
* Search Jobs
* Apply for Jobs
* View Applications
* Manage Profile

### AI Features

* Resume Skill Extraction using PyPDF2
* Resume-Job Match Percentage
* Applicant Ranking Based on Match Score

---

## 🛠️ Technologies Used

### Backend

* Python
* Django

### Database

* MySQL

### Frontend

* HTML
* CSS
* Bootstrap

### AI / Resume Processing

* PyPDF2

### Version Control

* Git
* GitHub

---

## 📂 Project Workflow

### Recruiter Workflow

1. Register/Login as Recruiter
2. Create Job Posts
3. View Applicants
4. Check AI Match Scores
5. Download Resumes
6. Select Suitable Candidates

### Job Seeker Workflow

1. Register/Login as Job Seeker
2. Upload Resume
3. AI Extracts Skills
4. Browse Jobs
5. Apply for Jobs
6. View Match Percentage

---

## 🤖 AI Resume Matching Process

1. User uploads a PDF resume.
2. System extracts text from the resume.
3. Technical skills are identified automatically.
4. Skills are stored in the database.
5. Skills are compared with job requirements.
6. Match percentage is calculated.
7. Applicants are ranked based on scores.

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <your-github-repository-url>
cd ai-job-portal
```

### Create Virtual Environment

```bash
python -m venv env
```

### Activate Environment

```bash
env\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Start Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

## 📈 Future Enhancements

* AI Job Recommendation System
* Email Notifications
* Interview Scheduling
* Analytics Dashboard
* Resume Shortlisting Automation

---

## 👩‍💻 Author

**Amisha Singh**

Python Developer | Django Developer
