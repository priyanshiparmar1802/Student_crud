
from fastapi import HTTPException
from models.student_model import Student

students = []

# CREATE
def add_student(student: Student):
    for s in students:
        if s.id == student.id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )

    students.append(student)
    return student


# READ ALL
def get_all_students():
    return students


# READ ONE
def get_student_by_id(student_id: int):
    for s in students:
        if s.id == student_id:
            return s

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# UPDATE
def update_student(student_id: int, student: Student):
    for index, s in enumerate(students):
        if s.id == student_id:
            if student.id != student_id:
                raise HTTPException(
                    status_code=400,
                    detail="Student ID cannot be changed"
                )

            students[index] = student
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# DELETE
def delete_student(student_id: int):
    for s in students:
        if s.id == student_id:
            students.remove(s)
            return

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
