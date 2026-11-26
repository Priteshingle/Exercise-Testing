from student_app import (
    add_student,
    get_student_by_email,
    calculate_average
)


def test_add_student():
    student = add_student(
        "Rahul",
        "rahul@gmail.com"
    )

    assert student["name"] == "Rahul"
    assert student["email"] == "rahul@gmail.com"


def test_find_student():
    add_student(
        "Priya",
        "priya@gmail.com"
    )

    student = get_student_by_email(
        "priya@gmail.com"
    )

    assert student["name"] == "Priya"


def test_average_marks():
    result = calculate_average([80, 90, 70])

    assert result == 80