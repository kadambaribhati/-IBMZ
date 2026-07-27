# IBM Z Summit 2026 – Volunteer Management System

## Project Overview
The **Volunteer Management System** is a web application designed to streamline duty allocation, shift scheduling, and real-time attendance tracking for technical volunteers at the **IBM Z Summit 2026**. Built to support a multi-track event hosting 500+ participants across technical workshops, hackathons, and guest sessions, this platform eliminates manual coordination bottlenecks and ensures optimal staffing coverage.

---

## Problem Statement
Coordinating event volunteers manually across simultaneous summit tracks leads to key operational challenges:
- **Shift Overlaps & Understaffing:** Lack of visibility into volunteer availability across venues (e.g., registration desk vs. hands-on labs).
- **Manual Attendance Tracking:** Difficulty verifying whether assigned volunteers have reported to their posts on time.
- **Communication Delays:** Inability to dynamically reassign duties when volunteers are unavailable.

This project addresses these challenges by centralizing volunteer registration, duty assignment, and shift check-ins into a unified dashboard.

---

## Features
- **Volunteer Registration:** Register volunteers with specialized roles (e.g., Registration Desk, Tech Lab Support, Hackathon Mentor, Hospitality).
- **Shift Rostering:** Assign clear time slots (Morning, Afternoon, Full Day) to prevent volunteer burnout and double-booking.
- **One-Click Check-In:** Live check-in action to mark when a volunteer reports for duty.
- **Real-Time Analytics Counter:** Live summary metrics displaying total assigned volunteers versus active checked-in staff.
- **Volunteer Management:** Instant duty roster updates with ability to remove or modify entries on the fly.

---

## Technology Stack
- **Language:** Python 3.x
- **Framework:** Flask (Lightweight WSGI web framework)
- **Database:** SQLite3 (Relational database for storing volunteer and shift data)
- **Frontend:** HTML5, Jinja2 Templates, Bootstrap 5 CSS Framework

---

## Setup Instructions

### Prerequisites
- Python 3.8+ installed on your local machine.

### Installation & Run Steps

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/IBMZ.git](https://github.com/YOUR-USERNAME/IBMZ.git)
   cd IBMZ
