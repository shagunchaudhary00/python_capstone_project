# ==================================================
# CUSTOM EXCEPTION
# ==================================================

class InvalidRollNumberError(Exception):
    """Raised when an invalid roll number is entered."""
    pass


# ==================================================
# STUDENT CLASS
# ==================================================

class Student:

    def __init__(self, roll_no, name, course):

        if not isinstance(roll_no, int) or roll_no <= 0:
            raise InvalidRollNumberError(
                "Roll number must be a positive integer!"
            )

        if not name.strip():
            raise ValueError("Student name cannot be empty!")

        if not course.strip():
            raise ValueError("Course cannot be empty!")

        # Encapsulation
        self.__roll_no = roll_no
        self.__name = name
        self.__course = course

    @property
    def roll_no(self):
        return self.__roll_no

    @property
    def name(self):
        return self.__name

    @property
    def course(self):
        return self.__course

    def display_details(self):
        return (
            f"Roll Number: {self.roll_no}\n"
            f"Name: {self.name}\n"
            f"Course: {self.course}"
        )

    def get_role(self):
        return "Student"


# ==================================================
# INHERITANCE AND METHOD OVERRIDING
# ==================================================

class ClassRepresentative(Student):

    def get_role(self):
        return "Class Representative"


# ==================================================
# COURSE CLASS
# ==================================================

class Course:

    def __init__(self, course_name, course_code):

        self.course_name = course_name
        self.course_code = course_code

    def display_course(self):
        return (
            f"Course Name: {self.course_name}\n"
            f"Course Code: {self.course_code}"
        )


# ==================================================
# ATTENDANCE CLASS
# ==================================================

class Attendance:

    def __init__(self):
        self.records = {}

    def mark_attendance(self, roll_no, status):

        if status not in ("Present", "Absent"):
            raise ValueError("Invalid attendance status!")

        self.records[roll_no] = status

    def display_attendance(self):

        print("\n--- Attendance Records ---")

        for roll_no, status in self.records.items():
            print(f"{roll_no}: {status}")

    def attendance_summary(self):

        total = len(self.records)

        present = list(
            self.records.values()
        ).count("Present")

        absent = list(
            self.records.values()
        ).count("Absent")

        percentage = (
            present / total * 100
            if total > 0 else 0
        )

        return {
            "total": total,
            "present": present,
            "absent": absent,
            "percentage": percentage
        }


# ==================================================
# RECURSIVE ATTENDANCE COUNT
# ==================================================

def recursive_attendance_count(statuses, index=0):

    if index == len(statuses):
        return 0

    current_count = (
        1 if statuses[index] == "Present" else 0
    )

    return current_count + recursive_attendance_count(
        statuses,
        index + 1
    )