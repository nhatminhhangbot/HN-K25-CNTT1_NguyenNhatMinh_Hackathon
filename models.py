from sqlalchemy import Column, Integer, String, Float
from database import Base


class CoursesModel(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    instructor_name = Column(String(100), nullable=False)
    tuition_fee = Column(Float, nullable=False)
