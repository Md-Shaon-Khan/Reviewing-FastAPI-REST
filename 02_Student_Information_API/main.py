from fastapi import FastAPI, HTTPException

app = FastAPI()

students = [
    {
        "id": 101,
        "name": "Rahim",
        "age": 22,
        "department": "IT"
    },
    {
        "id": 102,
        "name": "Karim",
        "age": 23,
        "department": "CSE"
    },
    {
        "id": 103,
        "name": "Sakib",
        "age": 21,
        "department": "IT"
    },
    {
        "id": 104,
        "name": "Nusrat",
        "age": 22,
        "department": "EEE"
    },
    {
        "id": 105,
        "name": "Mim",
        "age": 24,
        "department": "CSE"
    }
]


@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.get("/search")
def search_students(department: str):
    result = []

    for student in students:
        if student["department"] == department:
            result.append(student)

    return result

@app.get("/search-age")
def search_by_age(age: int):
    result = []

    for student in students:
        if student[age] == age:
            result.append(student)

    return result

@app.get("/filter")
def filter_students(department: str, age: int):

    result = []

    for student in students:

        if student["department"] == department and student["age"] == age:
            result.append(student)

    return result

@app.get("/filter-optional")
def filter_optional(
    department: str,
    age: int | None = None
):

    result = []

    for student in students:

        if student["department"] == department:

            if age is None or student["age"] == age:
                result.append(student)

    return result