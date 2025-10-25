available_courses = {"Python", "Data Science", "Web Development", "Machine Learning", "AI Fundamentals"}

student_courses = set()

def enroll_course(course_name):
    if course_name in available_courses:
        student_courses.add(course_name)
        print(f"✅ You have successfully enrolled in '{course_name}'.")
    else:
        print("❌ Course not found!")

def remove_course(course_name):
    if course_name in student_courses:
        student_courses.remove(course_name)
        print(f"🗑️ You have dropped the course '{course_name}'.")
    else:
        print("⚠️ You are not enrolled in that course.")

def show_enrolled_courses():
    if student_courses:
        print("\n📘 Your Enrolled Courses:")
        for course in student_courses:
            print(f"- {course}")
    else:
        print("\n You are not enrolled in any courses.")

print("🎯 Available Courses:", available_courses)

enroll_course("Python")
enroll_course("AI Fundamentals")
enroll_course("Cyber Security")  
remove_course("Python")
show_enrolled_courses()
