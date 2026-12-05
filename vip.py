# student_performance.py
# Analyzes student marks and generates academic performance reports.

PASS_MARK = 40          # Minimum percentage to pass
MAX_MARK_PER_SUBJECT = 100


def get_grade(percentage):
    """Return a letter grade based on the percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def get_status(percentage):
    """Return Pass or Fail based on the pass mark."""
    return "Pass" if percentage >= PASS_MARK else "Fail"


def input_marks(subjects):
    """Collect marks for each subject from the user and return a dictionary."""
    marks = {}
    for subject in subjects:
        while True:
            try:
                mark = float(input(f"  Enter marks for {subject} (0-{MAX_MARK_PER_SUBJECT}): "))
                if 0 <= mark <= MAX_MARK_PER_SUBJECT:
                    marks[subject] = mark
                    break
                print("  Marks must be between 0 and 100. Try again.")
            except ValueError:
                print("  Invalid input. Please enter a number.")
    return marks


def analyze_student(name, marks):
    """Calculate total, average, percentage, grade, and status for one student."""
    total = sum(marks.values())
    max_total = len(marks) * MAX_MARK_PER_SUBJECT
    average = total / len(marks)
    percentage = (total / max_total) * 100

    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": round(average, 2),
        "percentage": round(percentage, 2),
        "grade": get_grade(percentage),
        "status": get_status(percentage),
    }


def display_report(result):
    """Print a formatted performance report for one student."""
    print("\n" + "=" * 50)
    print(f"  PERFORMANCE REPORT: {result['name']}")
    print("=" * 50)

    print(f"{'Subject':<20}{'Marks':>10}")
    print("-" * 30)
    for subject, mark in result["marks"].items():
        print(f"{subject:<20}{mark:>10.1f}")

    print("-" * 30)
    print(f"{'Total':<20}{result['total']:>10.1f}")
    print(f"{'Average':<20}{result['average']:>10.2f}")
    print(f"{'Percentage':<20}{result['percentage']:>9.2f}%")
    print(f"{'Grade':<20}{result['grade']:>10}")
    print(f"{'Status':<20}{result['status']:>10}")
    print("=" * 50)


def display_class_summary(results):
    """Print a summary table and statistics for the whole class."""
    print("\n" + "=" * 60)
    print("  CLASS SUMMARY")
    print("=" * 60)
    print(f"{'Name':<20}{'Total':>10}{'Average':>10}{'Grade':>8}{'Status':>10}")
    print("-" * 60)

    for r in results:
        print(f"{r['name']:<20}{r['total']:>10.1f}{r['average']:>10.2f}"
              f"{r['grade']:>8}{r['status']:>10}")

    passed = [r for r in results if r["status"] == "Pass"]
    class_average = sum(r["percentage"] for r in results) / len(results)
    top_student = max(results, key=lambda r: r["percentage"])

    print("-" * 60)
    print(f"Total students:     {len(results)}")
    print(f"Passed:             {len(passed)}")
    print(f"Failed:             {len(results) - len(passed)}")
    print(f"Pass rate:          {len(passed) / len(results) * 100:.1f}%")
    print(f"Class average:      {class_average:.2f}%")
    print(f"Top performer:      {top_student['name']} ({top_student['percentage']:.2f}%)")
    print("=" * 60)


def main():
    print("=== Student Academic Performance Analyzer ===\n")

    subjects = ["Math", "Science", "English", "History", "Computer"]

    try:
        num_students = int(input("Enter the number of students: "))
    except ValueError:
        print("Invalid number. Exiting.")
        return

    results = []  # List of dictionaries, one per student

    for i in range(1, num_students + 1):
        name = input(f"\nEnter name of student {i}: ").strip()
        print(f"Enter marks for {name}:")
        marks = input_marks(subjects)
        results.append(analyze_student(name, marks))

    for result in results:
        display_report(result)

    display_class_summary(results)


if __name__ == "__main__":
    main()