# 📅 My Twin AI

### AI-Powered Academic Schedule Management System

## 📖 Project Overview

My Twin AI is an academic productivity platform developed to help students manage their classes, assignments, and examinations in one centralized system. The application combines scheduling, conflict detection, Google Calendar synchronization, email reminders, and an AI-powered assistant to improve time management and academic planning.

The system allows students to maintain their academic schedules digitally, track important deadlines, identify available free time, and receive personalized assistance based on their own schedule data.

---

# 🎯 Problem Statement

Students often manage classes, assignments, and examinations manually, which can lead to:

* Missing assignment deadlines
* Overlapping schedules and conflicts
* Difficulty organizing academic activities
* Poor time management
* Lack of a centralized planning system

My Twin AI addresses these issues by providing an intelligent and user-friendly academic management platform.

---

# 🎯 Objectives

* To develop an AI-powered academic scheduling system.
* To provide centralized management of classes, assignments, and examinations.
* To detect scheduling conflicts automatically.
* To synchronize academic events with Google Calendar.
* To generate reminders for important deadlines.
* To provide an AI assistant for schedule-related queries.
* To help students identify available free time for study planning.

---

# 🚀 Features Implemented

## 🔐 User Authentication

* User Registration and Login
* User-specific session management
* Secure data access for each user

## 📚 Timetable Management

* Add class schedules
* Store subject and faculty information
* Day-wise timetable management
* Automatic schedule conflict detection
* Delete classes

## 📝 Assignment Tracker

* Add assignments
* Set deadlines and priorities
* Track assignment status
* View and delete assignments

## 🎓 Exam Manager

* Add examination schedules
* View upcoming exams
* Delete exams
* User-specific exam management

## 🤖 AI Assistant

* Gemini AI-powered assistant
* Answers schedule-related questions
* Provides responses based on the logged-in user's data

## 📅 Google Calendar Integration

* Google OAuth authentication
* Automatic event creation for classes and exams
* Calendar synchronization

## ⏰ Email Reminder System

* Reminder notifications for assignments and exams
* User-specific reminders
* Scheduled execution using Windows Task Scheduler

## 🕒 Free Time Finder

* Identifies available free slots between scheduled activities
* Helps students plan study sessions and personal activities

## 📊 Dashboard

* Overview of classes, assignments, and examinations
* Displays upcoming academic activities
* Provides a centralized view of user schedules

---

# 🏗️ System Architecture

```text
Streamlit User Interface
          ↓
Authentication Module
          ↓
SQLite Database
          ↓
Academic Modules
(Classes, Assignments, Exams)
          ↓
AI Assistant (Gemini API)
          ↓
Google Calendar Integration
          ↓
Email Reminder Service
          ↓
Free Time Finder & Conflict Detection
```

---

# 🛠️ Technologies Used

| Technology          | Purpose                  |
| ------------------- | ------------------------ |
| Python              | Backend Development      |
| Streamlit           | User Interface           |
| SQLite              | Database Management      |
| Pandas              | Data Processing          |
| Google Gemini       | AI Assistant             |
| Google Calendar API | Calendar Synchronization |
| LangChain           | Gemini Integration       |
| SMTP (Gmail)        | Email Reminders          |
| datetime            | Date and Time Handling   |

---

# 📂 Project Structure

```text
MyTwinAI/
├── app.py
├── Authentication.py
├── README.md
├── requirements.txt
├── data/
├── views/
└── services/
```

---

# ▶️ How to Run the Project

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

---

# 🎓 Learning Outcomes

* Full-Stack Python Application Development
* Database Management using SQLite
* Google Calendar API Integration
* Conversational AI using Gemini
* User Authentication and Session Management
* Scheduling and Conflict Detection
* Reminder Automation
* Academic Productivity Application Design

---
📽️ Project Demo:  
👉 [Watch Demo Video](https://drive.google.com/file/d/1o4sYcKxMQl_sn8Mw4rqyar_oqudmI-WY/view?usp=drive_link)

---
# 📌 Conclusion

My Twin AI provides an intelligent and centralized solution for managing academic activities. By integrating AI assistance, calendar synchronization, reminders, conflict detection, and schedule management, the system helps students organize their academic responsibilities efficiently and improve their productivity and time management skills.

