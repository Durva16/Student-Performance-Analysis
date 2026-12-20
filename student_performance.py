"""
Student Academic Performance Analysis
Uses NumPy, Pandas, and Matplotlib.
Run: python student_performance.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "students.csv"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

SUBJECTS = ["Mathematics", "Science", "English", "Computer", "History"]


def grade_from_average(mark):
    """Return a grade based on the student's average percentage."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    if mark >= 50:
        return "E"
    return "F"


def load_and_clean_data(file_path):
    """Load CSV data, report missing values, and fill missing marks."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Could not find {file_path.name}. Keep it in the project folder."
        )

    data = pd.read_csv(file_path)
    required_columns = ["Student_ID", "Student_Name"] + SUBJECTS
    missing_columns = [col for col in required_columns if col not in data.columns]
    if missing_columns:
        raise ValueError(f"CSV is missing these columns: {missing_columns}")

    print("\n--- DATASET PREVIEW ---")
    print(data.head().to_string(index=False))

    print("\n--- MISSING VALUES BEFORE CLEANING ---")
    missing_report = data[required_columns].isnull().sum()
    print(missing_report.to_string())

    # Convert subject columns to numeric values; invalid entries become missing.
    for subject in SUBJECTS:
        data[subject] = pd.to_numeric(data[subject], errors="coerce")

    # Fill a missing mark with that subject's class average.
    for subject in SUBJECTS:
        subject_average = data[subject].mean()
        if pd.isna(subject_average):
            subject_average = 0
        data[subject] = data[subject].fillna(subject_average)

    return data, missing_report


def analyze_performance(data):
    """Calculate totals, averages, grades, and performance summaries."""
    data["Total_Marks"] = data[SUBJECTS].sum(axis=1)
    data["Average_Marks"] = data[SUBJECTS].mean(axis=1).round(2)
    data["Grade"] = data["Average_Marks"].apply(grade_from_average)

    # NumPy is used to calculate overall statistics.
    all_marks = data[SUBJECTS].to_numpy(dtype=float)
    print("\n--- OVERALL STATISTICS ---")
    print(f"Class average: {np.mean(data['Average_Marks']):.2f}")
    print(f"Highest student average: {np.max(data['Average_Marks']):.2f}")
    print(f"Lowest student average: {np.min(data['Average_Marks']):.2f}")
    print(f"Overall subject-mark average: {np.mean(all_marks):.2f}")

    print("\n--- STUDENT RESULTS ---")
    print(data[["Student_Name", "Total_Marks", "Average_Marks", "Grade"]]
          .sort_values("Average_Marks", ascending=False).to_string(index=False))

    print("\n--- SUBJECT-WISE AVERAGES ---")
    subject_averages = data[SUBJECTS].mean().round(2)
    print(subject_averages.to_string())

    top_student = data.loc[data["Average_Marks"].idxmax()]
    support_student = data.loc[data["Average_Marks"].idxmin()]
    print("\n--- PERFORMANCE INSIGHTS ---")
    print(f"Top performer: {top_student['Student_Name']} "
          f"({top_student['Average_Marks']:.2f}, Grade {top_student['Grade']})")
    print(f"Needs the most support: {support_student['Student_Name']} "
          f"({support_student['Average_Marks']:.2f}, Grade {support_student['Grade']})")
    print(f"Students scoring 75 or above: {(data['Average_Marks'] >= 75).sum()}")
    print(f"Students scoring below 50: {(data['Average_Marks'] < 50).sum()}")

    return subject_averages


def create_charts(data, subject_averages):
    """Save a student-average bar chart and a grade-distribution pie chart."""
    # Chart 1: average marks of each student.
    sorted_data = data.sort_values("Average_Marks", ascending=False)
    plt.figure(figsize=(10, 6))
    plt.bar(sorted_data["Student_Name"], sorted_data["Average_Marks"])
    plt.title("Student Average Marks")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "student_average_chart.png", dpi=150)
    plt.close()

    # Chart 2: number of students in each grade.
    grade_order = ["A", "B", "C", "D", "E", "F"]
    grade_counts = data["Grade"].value_counts().reindex(grade_order, fill_value=0)
    grade_counts = grade_counts[grade_counts > 0]
    plt.figure(figsize=(7, 7))
    plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
            startangle=90)
    plt.title("Grade Distribution")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "grade_distribution_chart.png", dpi=150)
    plt.close()

    # Chart 3: average marks by subject.
    plt.figure(figsize=(8, 5))
    plt.bar(subject_averages.index, subject_averages.values)
    plt.title("Subject-wise Class Average")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "subject_average_chart.png", dpi=150)
    plt.close()


def main():
    print("=" * 55)
    print("STUDENT ACADEMIC PERFORMANCE ANALYSIS")
    print("=" * 55)

    try:
        data, missing_report = load_and_clean_data(DATA_FILE)
        subject_averages = analyze_performance(data)
        create_charts(data, subject_averages)

        output_file = BASE_DIR / "student_analysis_results.csv"
        data.to_csv(output_file, index=False)

        print("\n--- COMPLETED ---")
        print(f"Cleaned analysis results saved to: {output_file.name}")
        print(f"Charts saved in: {CHART_DIR.name}/")
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
