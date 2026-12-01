# 📊 Smart Attendance Tracker

A Python desktop application built with **Tkinter**, **Pandas**, and **Matplotlib** to manage student attendance, track records, and generate visual analytics and reports.

---

## ✨ Features

- **Mark Attendance:** Easily record daily attendance for enrolled students.
- **Student Management:** Add new students and view the complete student roster.
- **Search & Individual Reports:** Look up individual student attendance history and percentages.
- **Automated Reports & Insights:** Generate summary insights (`attendance_insights.txt`) and visual charts:
  - Daily Attendance Trend (`daily_attendance_trend.png`)
  - Attendance Distribution (`attendance_distribution.png`)
  - Student-Wise Attendance (`student_attendance.png`)
- **CSV-Based Storage:** Lightweight, human-readable data persistence (`students.csv` and `attendance.csv`).

---

## 🗂️ Project Structure

```text
python_capstone_project/
├── Smart_attendance_tracker/
│   ├── main.py                  # Main Tkinter GUI application entry point
│   ├── models.py                # Data models for students and attendance records
│   ├── storage.py               # CSV file handling and data persistence
│   ├── analysis.py              # Data analysis and Matplotlib chart generation
│   └── generate_sample_data.py  # Script to populate sample student/attendance data
├── data/
│   ├── students.csv             # Student records database
│   └── attendance.csv           # Daily attendance logs
└── reports/
    ├── daily_attendance_trend.png
    ├── attendance_distribution.png
    ├── student_attendance.png
    └── attendance_insights.txt
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have **Python 3.8+** installed on your system. Install the required libraries using `pip`:

```bash
pip install pandas matplotlib
```

*(Note: `tkinter` comes pre-installed with standard Python distributions on Windows and macOS.)*

### Running the Application

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd python_capstone_project/python_capstone_project
   ```

2. **Launch the tracker:**
   ```bash
   python Smart_attendance_tracker/main.py
   ```

3. *(Optional)* **Generate sample data** if starting fresh:
   ```bash
   python Smart_attendance_tracker/generate_sample_data.py
   ```

---

## 📈 Sample Reports

Generated charts are automatically saved inside the `reports/` directory when clicking **Generate Charts & Insights** inside the app:

| Daily Trend | Attendance Distribution |
| :---: | :---: |
| ![Daily Attendance Trend](python_capstone_project/reports/daily_attendance_trend.png) | ![Attendance Distribution](python_capstone_project/reports/attendance_distribution.png) |

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **UNIVERSITY:** K.R. Mangalam University
- **Data Analysis:** Pandas
- **Data Visualization:** Matplotlib
- **Storage:** CSV

---

## 👤 Author

- **Shagun Chaudhary:** 2601010215
- **SEMESTER:** - 1st Semester
- **SECTION:** - B 
- **SUBJECT:** - Programming for Problem Solving using Python
- **FACULTY MENTOR:** - Jyoti Yadav

---

GitHub: [@shagunchaudhary00](https://github.com)
