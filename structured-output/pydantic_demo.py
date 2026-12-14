from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):

    name: str = "harkirat"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt = 0, lt = 10)

new_student = {'age': 32, 'email':'abc@gmail.com', 'cgpa': 5, 'description': 'Adeciaml value representing the cgpa of the student',
               }

student = Student(**new_student)

student_dict = print(dict(student))

print(student_dict['age'])

student_json = student.model_dump_json()