attendance = set()

def mark_attendance(name):
    attendance.add(name)
    print(f"{name} marked as present.")

def remove_student(name):
    if name in attendance:
        attendance.remove(name)
        print(f"{name} marked as absent.")
    else:
        print(f"{name} is not in the attendance list.")

def display_attendance():
    if attendance:
        print("\n Students Present Today:")
        for student in attendance:
            print(f"- {student}")
    else:
        print("\n❌ No students present.")

mark_attendance("Anu")
mark_attendance("Banu")
mark_attendance("Charu")
display_attendance()
remove_student("Banu")
display_attendance()
