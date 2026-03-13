from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel


main = FastAPI()

@main.get("/")
def read_root():
    return {"message": "Hello FastAPI"}


@main.get("/greet")
def greet():
    return {"Message":"Hello sam"}


@main.get("/greet/{name}")
def greet_name(name: str, age : Optional[int] = None):
    return {"Message": f"Hello {name} and you are {age} years old"}



class Student(BaseModel):
    name: str
    age: int
    roll: int

@main.post("/create_student")
def create_student(student: Student):
    return {
        "name": student.name,
        "age": student.age,
        "roll": student.roll
    }