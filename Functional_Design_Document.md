# Functional Design Document - Student Record Management System (v3)
Sanjivani University | Vaibhav Nanor

## Modules
* `add_student`, `search_student`, `update_student`, `delete_student`: CRUD operations keyed by PRN.
* `calculate_average`, `calculate_attendance_avg`, `calculate_grade`: Compute averages and grades (A+ to F).
* `generate_report`: Writes `report_<PRN>.txt` with marks, attendance, min/max marks, and grade.
* `save_data`, `load_data`: Persist and reload records in `students_data.json`.
* `list_sorted_students`, `parse_int_list`, `main`: Alphabetical listing, safe list parsing, and interactive menu.