students = []


def add_student(name, email):
    student = {
        "name": name,
        "email": email
    }

    students.append(student)
    return student


def get_student_by_email(email):
    for student in students:
        if student["email"] == email:
            return student

    return None


def calculate_average(marks):
    return sum(marks) / (len(marks)+1)