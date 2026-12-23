from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from pydantic import BaseModel
from bson import ObjectId

app = FastAPI()


client = MongoClient("mongodb://localhost:27017")

db = client["Student_DB"]

student_collection = db["Students"]

@app.get("/")
def home():
    return {
        "message": "FastAPI with MongoDB is running"
    }

@app.get("/db-check")
def database_check():

    try:
        client.admin.command("ping")
        return{
            "message": "MongoDB connected Successfully"
        }
    except Exception as e:
        return {
            "message": "MongoDB connection Failed",
            "error": str(e)
        }

class Student(BaseModel):
    name : str
    email: str
    course : str

class StudentUpdate(BaseModel):
    name : str | None = None
    email : str | None =  None
    course : str | None = None


def format_student(student):
    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "email": student["email"],
        "course": student["course"]
    }


@app.post("/student")
def create_student(student: Student):
    student_data = student.model_dump()

    result = student_collection.insert_one(student_data)

    return {
        "message": "Student Created Successfully",
        "student_id": str(result.inserted_id)
    }


@app.get("/students")
def get_students():
    students = student_collection.find()

    result = []

    for student in students:
        result.append(format_student(student))

    return result

@app.get("/student/{student_id}")
def get_students(student_id: str):
    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code = 400,
            detail = "Invalid Student ID"
        )
    
    student = student_collection.find_one({
        "_id": ObjectId(student_id)
    })

    if student:
        return format_student(student)

    return {
        "message" : "Student Not Found"
    }


@app.put("/student/{student_id}")
def update_student(student_id: str, student: Student):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    student_data = student.model_dump()

    result = student_collection.update_one(
        {"_id": ObjectId(student_id)},
        {"$set": student_data}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student details updated successfully"
    }

@app.patch("/student/{student_id}")
def patch_student(student_id: str, student: StudentUpdate):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    # Check whether the student exists
    existing_student = student_collection.find_one({
        "_id": ObjectId(student_id)
    })

    if existing_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Update only the fields provided
    if student.name is not None:
        student_collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$set": {"name": student.name}}
        )

    if student.email is not None:
        student_collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$set": {"email": student.email}}
        )

    if student.course is not None:
        student_collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$set": {"course": student.course}}
        )

    return {
        "message": "Student details updated successfully"
    }

@app.delete("/student/{student_id}")
def delete_student(student_id: str):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    result = student_collection.delete_one({
        "_id": ObjectId(student_id)
    })

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }