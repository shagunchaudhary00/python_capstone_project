import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

from models import recursive_attendance_count


# ==================================================
# FILE PATH
# ==================================================

ATTENDANCE_FILE = "data/attendance.csv"
STUDENTS_FILE = "data/students.csv"


# ==================================================
# LOAD AND CLEAN ATTENDANCE DATA
# ==================================================

def load_attendance_data():

    if not os.path.exists(ATTENDANCE_FILE):
        print("Attendance file not found!")
        return None

    df = pd.read_csv(ATTENDANCE_FILE)

    if df.empty:
        print("No attendance records available!")
        return None

    # Clean roll numbers
    df["roll_no"] = pd.to_numeric(
        df["roll_no"],
        errors="coerce"
    )

    df = df.dropna(
        subset=["roll_no", "date", "status"]
    )

    df["roll_no"] = df["roll_no"].astype(int)

    # Clean dates
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df = df.dropna(subset=["date"])

    # Clean attendance status
    df["status"] = (
        df["status"]
        .astype(str)
        .str.strip()
        .str.capitalize()
    )

    df = df[
        df["status"].isin(["Present", "Absent"])
    ]

    if df.empty:
        print("No valid attendance records found!")
        return None

    return df


# ==================================================
# CALCULATE ATTENDANCE
# ==================================================

def calculate_attendance():

    df = load_attendance_data()

    if df is None:
        return None

    if not os.path.exists(STUDENTS_FILE):
        print("Student file not found!")
        return None

    students = pd.read_csv(STUDENTS_FILE)

    if students.empty:
        return None

    students["roll_no"] = pd.to_numeric(
        students["roll_no"],
        errors="coerce"
    )

    students = students.dropna(subset=["roll_no"])

    student_roll_numbers = (
        students["roll_no"].astype(int).unique()
    )

    # Group attendance by roll number
    summary = df.groupby("roll_no")["status"].agg(
        total_classes="count",
        present=lambda values: (
            values == "Present"
        ).sum()
    )

    # Include students who have no attendance records
    summary = summary.reindex(
        student_roll_numbers,
        fill_value=0
    )

    summary["total_classes"] = (
        summary["total_classes"].astype(int)
    )

    summary["present"] = (
        summary["present"].astype(int)
    )

    summary["percentage"] = np.where(
        summary["total_classes"] > 0,
        (
            summary["present"]
            / summary["total_classes"]
        ) * 100,
        0
    )

    # Sort using a lambda function
    summary = summary.sort_values(
        by="percentage",
        key=lambda values: values,
        ascending=False
    )

    return summary


# ==================================================
# ATTENDANCE STATISTICS
# ==================================================

def show_attendance_statistics():

    summary = calculate_attendance()

    if summary is None:
        return

    percentages = summary["percentage"].to_numpy()

    print("\n--- Attendance Statistics ---")

    print(
        "Average Attendance:",
        round(np.mean(percentages), 2),
        "%"
    )

    print(
        "Highest Attendance:",
        round(np.max(percentages), 2),
        "%"
    )

    print(
        "Lowest Attendance:",
        round(np.min(percentages), 2),
        "%"
    )

    print(
        "Standard Deviation:",
        round(np.std(percentages), 2)
    )


# ==================================================
# IDENTIFY STUDENTS BELOW 75%
# ==================================================

def show_defaulters():

    summary = calculate_attendance()

    if summary is None:
        return

    defaulters = [
        roll_no
        for roll_no, percentage
        in summary["percentage"].items()
        if percentage < 75
    ]

    print("\n--- Students Below 75% Attendance ---")

    if defaulters:

        for roll_no in defaulters:
            print("Roll Number:", roll_no)

    else:
        print("No defaulters found!")


# ==================================================
# GENERATE THREE CHARTS
# ==================================================

def generate_charts():

    df = load_attendance_data()

    if df is None:
        return

    summary = calculate_attendance()

    if summary is None:
        return

    os.makedirs("reports", exist_ok=True)

    # --------------------------------------------------
    # CHART 1: STUDENT-WISE ATTENDANCE BAR CHART
    # --------------------------------------------------

    plt.figure(figsize=(12, 6))

    plt.bar(
        summary.index.astype(str),
        summary["percentage"]
    )

    plt.axhline(
        y=75,
        linestyle="--",
        label="75% Attendance Requirement"
    )

    plt.title("Student-wise Attendance Percentage")
    plt.xlabel("Roll Number")
    plt.ylabel("Attendance Percentage")

    plt.xticks(rotation=90)
    plt.ylim(0, 110)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "reports/student_attendance.png"
    )

    plt.close()

    # --------------------------------------------------
    # CHART 2: PRESENT VS ABSENT PIE CHART
    # --------------------------------------------------

    present = int(
        (df["status"] == "Present").sum()
    )

    absent = int(
        (df["status"] == "Absent").sum()
    )

    plt.figure(figsize=(7, 7))

    if present + absent > 0:

        plt.pie(
            [present, absent],
            labels=["Present", "Absent"],
            autopct="%1.1f%%",
            startangle=90
        )

    plt.title("Overall Attendance Distribution")

    plt.savefig(
        "reports/attendance_distribution.png"
    )

    plt.close()

    # --------------------------------------------------
    # CHART 3: DAILY ATTENDANCE TREND LINE CHART
    # --------------------------------------------------

    daily = (
        df.groupby(["date", "status"])
        .size()
        .unstack(fill_value=0)
        .sort_index()
    )

    if "Present" not in daily.columns:
        daily["Present"] = 0

    if "Absent" not in daily.columns:
        daily["Absent"] = 0

    plt.figure(figsize=(10, 6))

    plt.plot(
        daily.index,
        daily["Present"],
        marker="o",
        label="Present"
    )

    plt.plot(
        daily.index,
        daily["Absent"],
        marker="o",
        label="Absent"
    )

    plt.title("Daily Attendance Trend")
    plt.xlabel("Date")
    plt.ylabel("Number of Students")
    plt.legend()

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        "reports/daily_attendance_trend.png"
    )

    plt.close()

    print("\nThree charts generated successfully!")


# ==================================================
# SAVE ATTENDANCE INSIGHTS
# ==================================================

def save_insights():

    summary = calculate_attendance()

    if summary is None:
        return

    os.makedirs("reports", exist_ok=True)

    percentages = summary["percentage"].to_numpy()

    average = np.mean(percentages)
    highest = np.max(percentages)
    lowest = np.min(percentages)
    standard_deviation = np.std(percentages)

    defaulters = [
        roll_no
        for roll_no, percentage
        in summary["percentage"].items()
        if percentage < 75
    ]

    with open(
        "reports/attendance_insights.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("SMART ATTENDANCE TRACKER\n")
        file.write("========================\n\n")

        file.write(
            f"Total Registered Students: {len(summary)}\n"
        )

        file.write(
            f"Average Attendance: {average:.2f}%\n"
        )

        file.write(
            f"Highest Attendance: {highest:.2f}%\n"
        )

        file.write(
            f"Lowest Attendance: {lowest:.2f}%\n"
        )

        file.write(
            f"Standard Deviation: "
            f"{standard_deviation:.2f}\n\n"
        )

        file.write("STUDENTS BELOW 75%\n")
        file.write("------------------\n")

        if defaulters:

            for roll_no in defaulters:
                file.write(f"Roll Number: {roll_no}\n")

        else:
            file.write("No defaulters found!\n")

        file.write("\nINDIVIDUAL ATTENDANCE\n")
        file.write("--------------------\n")

        for roll_no, row in summary.iterrows():

            file.write(
                f"Roll Number: {roll_no} | "
                f"Attendance: "
                f"{row['percentage']:.2f}%\n"
            )

    print("Attendance insights saved successfully!")