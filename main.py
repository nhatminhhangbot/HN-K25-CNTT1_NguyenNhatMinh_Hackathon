from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import CoursesModel
from schemas import CourseCreate, CourseUpdate, CourseResponse
import service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "API đang chạy"
    }


@app.get("/courses", response_model=list[CourseResponse])
def handle_get_courses(db: Session = Depends(get_db)):
    return service.get_all_courses(db=db)


@app.get("/courses/search?category=...", response_model=list[CourseResponse])
def handle_search_courses(category: str, db: Session = Depends(get_db)):
    return service.search_courses_by_category(category=category, db=db)


@app.get("/courses/{course_id}", response_model=CourseResponse)
def handle_get_course_detail(course_id: int, db: Session = Depends(get_db)):
    return service.get_course_detail(course_id=course_id, db=db)


@app.post("/courses", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def handle_create_course(course_in: CourseCreate, db: Session = Depends(get_db)):
    return service.create_course(course_in=course_in, db=db)


@app.put("/courses/{course_id}", response_model=CourseResponse)
def handle_update_course(course_id: int, course_in: CourseUpdate, db: Session = Depends(get_db)):
    return service.update_course(course_id=course_id, course_in=course_in, db=db)


@app.delete("/courses/{course_id}", response_model=dict)
def handle_delete_course(course_id: int, db: Session = Depends(get_db)):
    return service.delete_course(course_id=course_id, db=db)
