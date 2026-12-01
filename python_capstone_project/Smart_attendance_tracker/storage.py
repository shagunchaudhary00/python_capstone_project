import csv
import os
from datetime import date

from models import Student


# ==================================================
# FILE PATHS
# ==================================================

STUDENTS_FILE = "data/students.csv"
ATTENDANCE_FILE = "data/attendance.csv"


# ==================================================
# LOAD STUDENTS
# ==================================================

def load_students():

    students = []

    if not os.path.exists(STUDENTS_FILE):
        return students

    with open(
        STUDENTS_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            student = Student(
                int(row["roll_no"]),
                row["name"],
                row["course"]
            )

            students.append(student)

    return students


# ==================================================
# SAVE ATTENDANCE
# ==================================================

def save_attendance(records):

    today = str(date.today())

    os.makedirs("data", exist_ok=True)

    existing_records = []

    # Read existing attendance records
    if os.path.exists(ATTENDANCE_FILE):

        with open(
            ATTENDANCE_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                # Preserve records from earlier dates.
                # Replace today's records to avoid duplicates.
                if row.get("date") != today:
                    existing_records.append(row)

    # Add the newly submitted attendance
    for roll_no, status in records.items():

        existing_records.append({
            "date": today,
            "roll_no": roll_no,
            "status": status
        })

    # Rewrite the CSV file
    with open(
        ATTENDANCE_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = ["date", "roll_no", "status"]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(existing_records)

    print("Attendance saved successfully!")


# ==================================================
# LOAD ATTENDANCE
# ==================================================

def load_attendance():

    records = []

    if not os.path.exists(ATTENDANCE_FILE):
        return records

    with open(
        ATTENDANCE_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            records.append(row)

    return records