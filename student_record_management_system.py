import csv
import os

FILE_NAME = "student_records.csv"
FIELDS = ["student_id", "name", "department",
          "semester", "email", "marks"]


def load_records():
    """Read all student records from the CSV file."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", newline="") as file:
        return list(csv.DictReader(file))


def save_records(records):
    """Write the complete record list to the CSV file."""
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def get_student_id():
    return input("Enter student ID: ").strip()


def read_student_details(student_id):
    name = input("Enter name: ").strip()
    department = input("Enter department: ").strip()
    semester = input("Enter semester: ").strip()
    email = input("Enter email: ").strip()
    marks = input("Enter marks (0-100): ").strip()

    if not all([name, department, semester, email, marks]):
        print("All fields are required.")
        return None

    if not semester.isdigit() or int(semester) <= 0:
        print("Semester must be a positive integer.")
        return None

    try:
        marks_value = float(marks)
    except ValueError:
        print("Marks must be numeric.")
        return None

    if not 0 <= marks_value <= 100:
        print("Marks must be between 0 and 100.")
        return None

    return {
        "student_id": student_id,
        "name": name,
        "department": department,
        "semester": str(int(semester)),
        "email": email,
        "marks": str(marks_value)
    }


def add_student():
    records = load_records()
    student_id = get_student_id()
    if not student_id:
        print("Student ID cannot be blank.")
        return

    if any(r["student_id"] == student_id for r in records):
        print("This student ID already exists.")
        return

    record = read_student_details(student_id)
    if record is not None:
        records.append(record)
        save_records(records)
        print("Student record added successfully.")


def view_students():
    records = load_records()
    if not records:
        print("No student records available.")
        return

    print("-" * 78)
    print(f"{'ID':<13}{'NAME':<18}{'DEPARTMENT':<18}"
          f"{'SEM':<6}{'MARKS':<8}")
    print("-" * 78)

    for r in records:
        print(f"{r['student_id']:<13}{r['name']:<18}"
              f"{r['department'][:16]:<18}"
              f"{r['semester']:<6}{r['marks']:<8}")

    print("-" * 78)


def search_student():
    student_id = get_student_id()
    for r in load_records():
        if r["student_id"] == student_id:
            print("Record found:", r)
            return
    print("Record not found.")


def update_student():
    records = load_records()
    student_id = get_student_id()

    for i, r in enumerate(records):
        if r["student_id"] == student_id:
            print("Enter the updated details.")
            new_record = read_student_details(student_id)

            if new_record is not None:
                records[i] = new_record
                save_records(records)
                print("Record updated successfully.")
            return

    print("Record not found.")


def delete_student():
    records = load_records()
    student_id = get_student_id()

    updated = [r for r in records if r["student_id"] != student_id]

    if len(updated) == len(records):
        print("Record not found.")
    else:
        save_records(updated)
        print("Record deleted successfully.")


def main():
    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you. Program closed.")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()        