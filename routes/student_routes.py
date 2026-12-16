
from fastapi import APIRouter, status, Response
from models.student_model import Student
from controllers import student_controller as controller

router = APIRouter()

# CREATE
@router.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: Student):
    return controller.add_student(student)


# READ ALL
@router.get("/students")
def read_students():
    return controller.get_all_students()


# READ ONE
@router.get("/students/{student_id}")
def read_student(student_id: int):
    return controller.get_student_by_id(student_id)


# UPDATE
@router.put("/students/{student_id}")
def edit_student(student_id: int, student: Student):
    return controller.update_student(student_id, student)


# DELETE
@router.delete("/students/{student_id}",
               status_code=status.HTTP_204_NO_CONTENT)
def remove_student(student_id: int):
    controller.delete_student(student_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
