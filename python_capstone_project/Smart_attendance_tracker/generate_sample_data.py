import csv
import os


# ==================================================
# FILE CONFIGURATION
# ==================================================

STUDENTS_FILE = "data/students.csv"

os.makedirs("data", exist_ok=True)


# ==================================================
# GENERATE SAMPLE STUDENTS
# ==================================================

def generate_students():

    if os.path.exists(STUDENTS_FILE):

        with open(
            STUDENTS_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)
            existing_students = list(reader)

        if existing_students:
            print(
                f"{len(existing_students)} student records "
                "already exist."
            )
            print("Existing records have been preserved.")
            return

    first_names = [
        "Aarav", "Aditi", "Arjun", "Ananya",
        "Rohan", "Priya", "Rahul", "Sneha",
        "Karan", "Ishita", "Dev", "Meera",
        "Kabir", "Diya", "Aditya", "Riya",
        "Vivaan", "Sanya", "Aryan", "Tanya"
    ]

    last_names = [
        "Sharma", "Verma", "Gupta", "Singh",
        "Kumar", "Mehta", "Malhotra", "Kapoor",
        "Joshi", "Agarwal"
    ]

    courses = [
        "B.Tech CSE",
        "B.Tech CSE",
        "B.Tech IT",
        "B.Tech AI & DS"
    ]

    students = []

    for i in range(60):

        first = first_names[i % len(first_names)]
        last = last_names[i % len(last_names)]

        name = f"{first} {last}"
        roll_no = 101 + i
        course = courses[i % len(courses)]

        students.append([
            roll_no,
            name,
            course
        ])

    with open(
        STUDENTS_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "roll_no",
            "name",
            "course"
        ])

        writer.writerows(students)

    print("60 sample students generated successfully!")


# ==================================================
# RUN PROGRAM
# ==================================================

if __name__ == "__main__":
    generate_students()