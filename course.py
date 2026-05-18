from fastapi import APIRouter
from model import Course
import json

course_router = APIRouter()


@course_router.post("/courses")
async def add_course(course: Course) -> dict:
    with open("courses.json", "r", encoding="utf-8") as f:
        course_list = json.load(f)

    course_list.append(course.dict())

    with open("courses.json", "w", encoding="utf-8") as f:
        json.dump(course_list, f, ensure_ascii=False, indent=2)

    return {
        "msg": "course added successfully"
    }

@course_router.get("/courses")
async def get_courses() -> list:
    with open("courses.json", "r", encoding="utf-8") as f:
        course_list = json.load(f)

    return course_list