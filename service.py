from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import CoursesModel
from schemas import CourseCreate, CourseUpdate


def get_all_courses(db: Session):
    return db.query(CoursesModel).all()


def search_courses_by_category(db: Session, category: str):
    return db.query(CoursesModel).filter(CoursesModel.category.like(f"%{category}%")).all()


def get_course_detail(db: Session, course_id: int):
    courses_found = db.query(CoursesModel).filter(
        CoursesModel.id == course_id).first()
    if not courses_found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy khóa học"
        )
    return courses_found


def create_course(db: Session, course_in: CourseCreate):
    new_course = CoursesModel(
        course_name=course_in.course_name,
        category=course_in.category,
        instructor_name=course_in.instructor_name,
        tuition_fee=course_in.tuition_fee
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course


def update_course(db: Session, course_id: int, course_in: CourseUpdate):
    courses_found = db.query(CoursesModel).filter(
        CoursesModel.id == course_id).first()
    if not courses_found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy khóa học"
        )

    courses_found.course_name = course_in.course_name
    courses_found.category = course_in.category
    courses_found.instructor_name = course_in.instructor_name
    courses_found.tuition_fee = course_in.tuition_fee

    db.commit()
    db.refresh(courses_found)
    return courses_found


def delete_course(db: Session, course_id: int):
    courses_found = db.query(CoursesModel).filter(
        CoursesModel.id == course_id).first()
    if not courses_found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy khóa học"
        )

    db.delete(courses_found)
    db.commit()
    return {
        "statusCode": 200,
        "message": "Đã xóa thành công",
        "data": None
    }
