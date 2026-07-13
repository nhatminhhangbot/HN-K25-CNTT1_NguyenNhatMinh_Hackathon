from pydantic import BaseModel


class CourseCreate(BaseModel):
    course_name: str
    category: str
    instructor_name: str
    tuition_fee: float


class CourseUpdate(BaseModel):
    course_name: str
    category: str
    instructor_name: str
    tuition_fee: float


class CourseResponse(BaseModel):
    id: int
    course_name: str
    category: str
    instructor_name: str
    tuition_fee: float
