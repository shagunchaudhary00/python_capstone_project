import tkinter as tk
from tkinter import messagebox
import csv

from storage import load_students, save_attendance
from models import Attendance, Student, InvalidRollNumberError

from analysis import (
    calculate_attendance,
    generate_charts,
    save_insights,
    show_attendance_statistics,
    show_defaulters
)


root = tk.Tk()
root.title("Smart Attendance Tracker")
root.geometry("900x750")
root.configure(bg="#F2F4F8")

attendance = Attendance()




heading = tk.Label(
    root,
    text="SMART ATTENDANCE TRACKER",
    font=("Arial", 24, "bold"),
    bg="#F2F4F8",
    fg="#263859"
)
heading.pack(pady=20)

welcome = tk.Label(
    root,
    text="Welcome! Manage student attendance easily.",
    font=("Arial", 13),
    bg="#F2F4F8"
)
welcome.pack(pady=5)


# ==================================================
# 1. MARK ATTENDANCE
# ==================================================

def mark_attendance():

    students = load_students()

    attendance_window = tk.Toplevel(root)
    attendance_window.title("Mark Attendance")
    attendance_window.geometry("800x650")
    attendance_window.configure(bg="#F2F4F8")

    heading = tk.Label(
        attendance_window,
        text="MARK STUDENT ATTENDANCE",
        font=("Arial", 20, "bold"),
        bg="#F2F4F8",
        fg="#263859"
    )
    heading.pack(pady=15)

    choices = {}

    # Scrollable student list
    container = tk.Frame(attendance_window)
    container.pack(fill="both", expand=True, padx=20)

    canvas = tk.Canvas(
        container,
        bg="#F2F4F8",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        container,
        orient="vertical",
        command=canvas.yview
    )

    scroll_frame = tk.Frame(canvas, bg="#F2F4F8")

    scroll_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0),
        window=scroll_frame,
        anchor="nw"
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Display all students
    for student in students:

        row = tk.Frame(scroll_frame, bg="white")
        row.pack(fill="x", padx=10, pady=4)

        name = tk.Label(
            row,
            text=f"{student.roll_no} - {student.name}",
            font=("Arial", 11),
            bg="white",
            width=30,
            anchor="w"
        )
        name.pack(side="left", padx=10, pady=8)

        status = tk.StringVar(value="")
        choices[student.roll_no] = status

        tk.Radiobutton(
            row,
            text="Present",
            variable=status,
            value="Present",
            bg="white"
        ).pack(side="left", padx=10)

        tk.Radiobutton(
            row,
            text="Absent",
            variable=status,
            value="Absent",
            bg="white"
        ).pack(side="left", padx=10)

    # Save attendance
    def save_records():

        for roll_no, status in choices.items():

            if status.get() == "":
                messagebox.showwarning(
                    "Incomplete Attendance",
                    "Please mark every student!"
                )
                return

        attendance.records = {
            roll_no: status.get()
            for roll_no, status in choices.items()
        }

        try:
            save_attendance(attendance.records)

            present = list(
                attendance.records.values()
            ).count("Present")

            absent = list(
                attendance.records.values()
            ).count("Absent")

            messagebox.showinfo(
                "Success",
                f"Attendance saved successfully!\n\n"
                f"Present: {present}\n"
                f"Absent: {absent}"
            )

            attendance_window.destroy()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    save_button = tk.Button(
        attendance_window,
        text="SAVE ATTENDANCE",
        font=("Arial", 13, "bold"),
        bg="#263859",
        fg="white",
        command=save_records
    )

    save_button.pack(pady=15)


# ==================================================
# 2. VIEW STUDENTS
# ==================================================

def view_students():

    students = load_students()

    student_window = tk.Toplevel(root)
    student_window.title("Student List")
    student_window.geometry("650x600")
    student_window.configure(bg="#F2F4F8")

    heading = tk.Label(
        student_window,
        text="REGISTERED STUDENTS",
        font=("Arial", 20, "bold"),
        bg="#F2F4F8",
        fg="#263859"
    )
    heading.pack(pady=15)

    count_label = tk.Label(
        student_window,
        text=f"Total Registered Students: {len(students)}",
        font=("Arial", 12, "bold"),
        bg="#F2F4F8"
    )
    count_label.pack(pady=5)

    container = tk.Frame(student_window)
    container.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    canvas = tk.Canvas(
        container,
        bg="#F2F4F8",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        container,
        orient="vertical",
        command=canvas.yview
    )

    scroll_frame = tk.Frame(canvas, bg="#F2F4F8")

    scroll_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0),
        window=scroll_frame,
        anchor="nw"
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for student in students:

        details = (
            f"{student.roll_no}  |  "
            f"{student.name}  |  "
            f"{student.course}"
        )

        label = tk.Label(
            scroll_frame,
            text=details,
            font=("Arial", 12),
            bg="white",
            width=60,
            anchor="w",
            pady=10
        )

        label.pack(pady=3, padx=5)


# ==================================================
# 3. VIEW GENERAL ATTENDANCE REPORT
# ==================================================

def view_reports():

    try:
        summary = calculate_attendance()

        if summary is None:
            messagebox.showinfo(
                "Reports",
                "No attendance records available yet."
            )
            return

        total = int(summary["total_classes"].sum())
        present = int(summary["present"].sum())
        absent = total - present

        percentage = (
            (present / total) * 100
            if total > 0 else 0
        )

        report = (
            f"Total Attendance Records: {total}\n"
            f"Present: {present}\n"
            f"Absent: {absent}\n"
            f"Overall Attendance: {percentage:.2f}%"
        )

        if percentage < 75:
            report += (
                "\n\nWarning: Attendance is below 75%!"
            )
        else:
            report += (
                "\n\nAttendance requirement satisfied!"
            )

        messagebox.showinfo(
            "Attendance Report",
            report
        )

    except Exception as error:
        messagebox.showerror(
            "Report Error",
            str(error)
        )


# ==================================================
# 4. INDIVIDUAL ATTENDANCE REPORT
# ==================================================

def view_individual_report():

    try:
        summary = calculate_attendance()

        if summary is None:
            messagebox.showinfo(
                "Individual Report",
                "No attendance records available yet."
            )
            return

        report = (
            "INDIVIDUAL ATTENDANCE REPORT\n"
            + "-" * 40 + "\n\n"
        )

        for roll_no, row in summary.iterrows():

            report += (
                f"Roll No: {roll_no}\n"
                f"Present: {row['present']}/"
                f"{row['total_classes']}\n"
                f"Attendance: {row['percentage']:.2f}%\n"
                f"{'-' * 30}\n"
            )

        # Scrollable report window
        report_window = tk.Toplevel(root)
        report_window.title("Individual Attendance Report")
        report_window.geometry("500x600")
        report_window.configure(bg="#F2F4F8")

        text_area = tk.Text(
            report_window,
            font=("Consolas", 11),
            wrap="word"
        )
        text_area.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        text_area.insert("1.0", report)
        text_area.config(state="disabled")

    except Exception as error:
        messagebox.showerror(
            "Report Error",
            str(error)
        )


# ==================================================
# 5. SEARCH STUDENT ATTENDANCE
# ==================================================

def search_student_report():

    search_window = tk.Toplevel(root)
    search_window.title("Search Student Attendance")
    search_window.geometry("400x250")
    search_window.configure(bg="#F2F4F8")

    tk.Label(
        search_window,
        text="ENTER STUDENT ROLL NUMBER",
        font=("Arial", 13, "bold"),
        bg="#F2F4F8"
    ).pack(pady=20)

    roll_entry = tk.Entry(
        search_window,
        font=("Arial", 12)
    )
    roll_entry.pack(pady=10)

    def search():

        try:
            roll_no = int(roll_entry.get())

            summary = calculate_attendance()

            if summary is None:
                messagebox.showinfo(
                    "Search",
                    "No attendance records available."
                )
                return

            if roll_no not in summary.index:
                messagebox.showwarning(
                    "Not Found",
                    "Student roll number not found!"
                )
                return

            row = summary.loc[roll_no]

            messagebox.showinfo(
                "Student Attendance",
                f"Roll Number: {roll_no}\n"
                f"Present: {int(row['present'])}\n"
                f"Total Classes: {int(row['total_classes'])}\n"
                f"Attendance: {row['percentage']:.2f}%"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid numeric roll number."
            )

    tk.Button(
        search_window,
        text="SEARCH",
        command=search,
        font=("Arial", 11, "bold"),
        bg="#6C63FF",
        fg="white"
    ).pack(pady=15)


# ==================================================
# 6. ADD NEW STUDENT
# ==================================================

def add_student():

    add_window = tk.Toplevel(root)
    add_window.title("Add New Student")
    add_window.geometry("450x350")
    add_window.configure(bg="#F2F4F8")

    tk.Label(
        add_window,
        text="REGISTER NEW STUDENT",
        font=("Arial", 16, "bold"),
        bg="#F2F4F8"
    ).pack(pady=20)

    tk.Label(
        add_window,
        text="Roll Number:",
        bg="#F2F4F8"
    ).pack()

    roll_entry = tk.Entry(
        add_window,
        font=("Arial", 12)
    )
    roll_entry.pack(pady=5)

    tk.Label(
        add_window,
        text="Student Name:",
        bg="#F2F4F8"
    ).pack()

    name_entry = tk.Entry(
        add_window,
        font=("Arial", 12)
    )
    name_entry.pack(pady=5)

    tk.Label(
        add_window,
        text="Course:",
        bg="#F2F4F8"
    ).pack()

    course_entry = tk.Entry(
        add_window,
        font=("Arial", 12)
    )
    course_entry.pack(pady=5)

    def save_student():

        try:
            roll_no = int(roll_entry.get())
            name = name_entry.get().strip()
            course = course_entry.get().strip()

            if not name or not course:
                messagebox.showwarning(
                    "Missing Details",
                    "Please fill in all fields."
                )
                return

            student = Student(
                roll_no,
                name,
                course
            )

            students = load_students()

            if any(
                s.roll_no == roll_no
                for s in students
            ):
                messagebox.showwarning(
                    "Duplicate Roll Number",
                    "This roll number already exists!"
                )
                return

            with open(
                "data/students.csv",
                "a",
                newline=""
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    student.roll_no,
                    student.name,
                    student.course
                ])

            messagebox.showinfo(
                "Success",
                f"{name} registered successfully!"
            )

            add_window.destroy()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid positive roll number."
            )

        except InvalidRollNumberError as error:
            messagebox.showerror(
                "Invalid Roll Number",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    tk.Button(
        add_window,
        text="REGISTER STUDENT",
        command=save_student,
        font=("Arial", 11, "bold"),
        bg="#6C63FF",
        fg="white",
        pady=8
    ).pack(pady=20)


# ==================================================
# 7. GENERATE CHARTS AND INSIGHTS
# ==================================================

def generate_reports():

    try:
        summary = calculate_attendance()

        if summary is None:
            messagebox.showinfo(
                "Reports",
                "No attendance records available yet."
            )
            return

        generate_charts()
        save_insights()

        show_attendance_statistics()
        show_defaulters()

        messagebox.showinfo(
            "Reports Generated",
            "Your charts and attendance insights "
            "have been saved in the reports folder!"
        )

    except Exception as error:
        messagebox.showerror(
            "Analysis Error",
            str(error)
        )


# ==================================================
# DASHBOARD BUTTON STYLE
# ==================================================

button_style = {
    "font": ("Arial", 12, "bold"),
    "bg": "#263859",
    "fg": "white",
    "width": 30,
    "height": 1,
    "cursor": "hand2"
}


# ==================================================
# DASHBOARD BUTTONS
# ==================================================

tk.Button(
    root,
    text="MARK ATTENDANCE",
    command=mark_attendance,
    **button_style
).pack(pady=7)


tk.Button(
    root,
    text="VIEW STUDENTS",
    command=view_students,
    **button_style
).pack(pady=7)


tk.Button(
    root,
    text="ADD NEW STUDENT",
    command=add_student,
    bg="#00897B",
    font=("Arial", 12, "bold"),
    fg="white",
    width=30,
    height=1,
    cursor="hand2"
).pack(pady=7)


tk.Button(
    root,
    text="VIEW REPORTS",
    command=view_reports,
    **button_style
).pack(pady=7)


tk.Button(
    root,
    text="INDIVIDUAL ATTENDANCE REPORT",
    command=view_individual_report,
    bg="#6C63FF",
    font=("Arial", 12, "bold"),
    fg="white",
    width=30,
    height=1,
    cursor="hand2"
).pack(pady=7)


tk.Button(
    root,
    text="SEARCH STUDENT ATTENDANCE",
    command=search_student_report,
    bg="#3949AB",
    font=("Arial", 12, "bold"),
    fg="white",
    width=30,
    height=1,
    cursor="hand2"
).pack(pady=7)


tk.Button(
    root,
    text="GENERATE CHARTS & INSIGHTS",
    command=generate_reports,
    **button_style
).pack(pady=7)


# ==================================================
# EXIT BUTTON
# ==================================================

tk.Button(
    root,
    text="EXIT",
    command=root.destroy,
    font=("Arial", 12, "bold"),
    bg="#A83232",
    fg="white",
    width=15,
    cursor="hand2"
).pack(pady=12)


# ==================================================
# RUN APPLICATION
# ==================================================

root.mainloop()