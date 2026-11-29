import json
import os
from datetime import datetime
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "students_data.json")
student_database = {}
department_set = set()
subject_set = set()
def rebuild_sets():
    department_set.clear()
    subject_set.clear()
    for info in student_database.values():
        dept = info.get("department")
        if dept:
            department_set.add(dept)
        for subj in info.get("subjects", []):
            subject_set.add(subj)
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    return "F"
def calculate_average(marks):
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)
def calculate_attendance_avg(attendance):
    if not attendance:
        return 0.0
    return round(sum(attendance) / len(attendance), 2)
def add_student(prn, reg_no, dob, name, dept, address, email, subjects, marks, attendance):
    prn = prn.strip()
    if not prn:
        raise ValueError("PRN cannot be empty.")
    if prn in student_database:
        raise ValueError(f"Student with PRN '{prn}' already exists.")
    if not (len(subjects) == len(marks) == len(attendance)) or len(subjects) == 0:
        raise ValueError("Subjects, marks, and attendance must be non-empty lists of equal length.")
    for m in marks:
        if m < 0 or m > 100:
            raise ValueError(f"Invalid mark {m}. Marks must be between 0 and 100.")
    for att in attendance:
        if att < 0 or att > 100:
            raise ValueError(f"Invalid attendance {att}%. Attendance must be between 0 and 100.")
    student_database[prn] = {
        "identity": [prn, reg_no.strip(), dob.strip()],
        "name": name.strip(),
        "department": dept.strip(),
        "contact": {
            "address": address.strip(),
            "email": email.strip()
        },
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance
    }
    rebuild_sets()
    print(f"Success: Student '{name.strip()}' (PRN: {prn}) added.")
def search_student(prn):
    prn = prn.strip()
    if prn not in student_database:
        raise KeyError(f"No student record found for PRN '{prn}'.")
    record = student_database[prn]
    avg_marks = calculate_average(record["marks"])
    avg_att = calculate_attendance_avg(record["attendance"])
    grade = calculate_grade(avg_marks)
    print(f"\nStudent Record: {record['name']}")
    print(f"Identity (PRN, Reg No, DOB): {tuple(record['identity'])}")
    print(f"Department: {record['department']}")
    print(f"Contact: {record['contact']['email']} | {record['contact']['address']}")
    print("Subject Breakdown:")
    for idx, (subj, mk, att) in enumerate(zip(record["subjects"], record["marks"], record["attendance"]), start=1):
        print(f"  {idx}. {subj}: Marks = {mk}/100, Attendance = {att}%")
    print(f"Average Marks: {avg_marks} | Grade: {grade} | Average Attendance: {avg_att}%")
def update_student(prn, new_marks, new_attendance):
    prn = prn.strip()
    if prn not in student_database:
        raise KeyError(f"Cannot update. Student with PRN '{prn}' not found.")
    record = student_database[prn]
    if len(new_marks) != len(record["subjects"]) or len(new_attendance) != len(record["subjects"]):
        raise ValueError(f"Must provide {len(record['subjects'])} entries each for marks and attendance.")
    for m in new_marks:
        if m < 0 or m > 100:
            raise ValueError(f"Invalid mark {m}. Marks must be between 0 and 100.")
    for a in new_attendance:
        if a < 0 or a > 100:
            raise ValueError(f"Invalid attendance {a}%. Attendance must be between 0 and 100.")
    record["marks"] = new_marks
    record["attendance"] = new_attendance
    print(f"Success: Updated records for PRN '{prn}'.")
def delete_student(prn):
    prn = prn.strip()
    if prn not in student_database:
        raise KeyError(f"Cannot delete. Student with PRN '{prn}' not found.")
    del student_database[prn]
    rebuild_sets()
    print(f"Success: Student record for PRN '{prn}' deleted.")
def generate_report(prn):
    prn = prn.strip()
    if prn not in student_database:
        raise KeyError(f"Cannot generate report. PRN '{prn}' not found.")
    record = student_database[prn]
    avg_marks = calculate_average(record["marks"])
    avg_att = calculate_attendance_avg(record["attendance"])
    grade = calculate_grade(avg_marks)
    highest_mark = max(record["marks"]) if record["marks"] else 0
    lowest_mark = min(record["marks"]) if record["marks"] else 0
    report_path = os.path.join(BASE_DIR, f"report_{prn}.txt")
    lines = [
        "SANJIVANI UNIVERSITY - STUDENT ACADEMIC REPORT",
        f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Name: {record['name']}",
        f"PRN: {record['identity'][0]} | Reg No: {record['identity'][1]} | DOB: {record['identity'][2]}",
        f"Department: {record['department']}",
        f"Email: {record['contact']['email']}",
        f"Address: {record['contact']['address']}",
        "Courses, Marks & Attendance:"
    ]
    for idx, (subj, mk, att) in enumerate(zip(record["subjects"], record["marks"], record["attendance"]), start=1):
        lines.append(f"  {idx}. {subj} | Marks: {mk}/100 | Attendance: {att}%")
    lines.extend([
        f"Highest Mark: {highest_mark}",
        f"Lowest Mark: {lowest_mark}",
        f"Average Marks: {avg_marks}",
        f"Final Grade: {grade}",
        f"Average Attendance: {avg_att}%"
    ])
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Success: Report card generated at {report_path}")
def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(student_database, f, indent=4)
    print(f"Success: Saved {len(student_database)} student record(s) to {DATA_FILE}")
def load_data():
    global student_database
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"Data file '{DATA_FILE}' does not exist.")
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    if not isinstance(loaded, dict):
        raise ValueError("Corrupted data format in save file.")
    student_database = loaded
    rebuild_sets()
    print(f"Success: Loaded {len(student_database)} student record(s) from {DATA_FILE}")
def list_sorted_students():
    if not student_database:
        print("No student records available.")
        return
    sorted_records = sorted(student_database.items(), key=lambda item: item[1]["name"].lower())
    print("\nRegistered Students (Alphabetical Order):")
    for idx, (prn, info) in enumerate(sorted_records, start=1):
        avg = calculate_average(info["marks"])
        print(f"  {idx}. {info['name']} (PRN: {prn}) | Dept: {info['department']} | Avg: {avg}")
def parse_int_list(raw_text, label):
    parts = [p.strip() for p in raw_text.split(",") if p.strip()]
    if not parts:
        raise ValueError(f"{label} cannot be empty.")
    values = []
    for p in parts:
        try:
            values.append(int(p))
        except ValueError:
            raise ValueError(f"Invalid integer '{p}' in {label}.")
    return values
def main():
    try:
        load_data()
    except FileNotFoundError:
        print("Initial launch: No existing data file found. Starting with a blank database.")
    except Exception as e:
        print(f"Notice: {e}")
    while True:
        print("\nStudent Record Management System (Version 3)")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Marks and Attendance")
        print("4. Delete Student")
        print("5. Generate Report Card")
        print("6. Save Records to File")
        print("7. Load Records from File")
        print("8. List Students Sorted by Name")
        print("9. Exit")
        choice = input("\nEnter choice (1-9): ").strip()
        try:
            if choice == "1":
                prn = input("Enter PRN: ")
                reg_no = input("Enter Registration Number: ")
                dob = input("Enter DOB (YYYY-MM-DD): ")
                name = input("Enter Student Name: ")
                dept = input("Enter Department: ")
                address = input("Enter Address: ")
                email = input("Enter Email: ")
                subjects = [s.strip() for s in input("Enter Subjects (comma-separated): ").split(",") if s.strip()]
                marks = parse_int_list(input("Enter Marks (comma-separated): "), "Marks")
                attendance = parse_int_list(input("Enter Attendance % (comma-separated): "), "Attendance")
                add_student(prn, reg_no, dob, name, dept, address, email, subjects, marks, attendance)
            elif choice == "2":
                prn = input("Enter PRN to search: ")
                search_student(prn)
            elif choice == "3":
                prn = input("Enter PRN to update: ")
                marks = parse_int_list(input("Enter New Marks (comma-separated): "), "New Marks")
                attendance = parse_int_list(input("Enter New Attendance % (comma-separated): "), "New Attendance")
                update_student(prn, marks, attendance)
            elif choice == "4":
                prn = input("Enter PRN to delete: ")
                delete_student(prn)
            elif choice == "5":
                prn = input("Enter PRN to generate report card: ")
                generate_report(prn)
            elif choice == "6":
                save_data()
            elif choice == "7":
                load_data()
            elif choice == "8":
                list_sorted_students()
            elif choice == "9":
                save_data()
                print("Exiting system. Goodbye!")
                break
            else:
                print("Invalid selection. Please choose an option from 1 to 9.")
        except (ValueError, KeyError, FileNotFoundError, OSError) as err:
            print(f"Error: {err}")
        except Exception as unexpected:
            print(f"Unexpected error: {unexpected}")
if __name__ == "__main__":
    main()