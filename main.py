"""
========== PHẦN 1: PHÂN TÍCH ==========

1. Input
POST /students
Request Body:
{
    "full_name": "...",
    "email": "...",
    "age": 20,
    "course": "...",
    "phone": "..."
}

Output:
- Thành công: 201 + thông tin học viên.
- Thất bại:
  + Thiếu trường bắt buộc.
  + Email sai định dạng.
  + Email đã tồn tại.

2. Giải pháp

Giải pháp 1:
- Nhận dữ liệu bằng dict và dùng if để tự validate.

Giải pháp 2:
- Dùng Pydantic (BaseModel, Field, EmailStr) để validate.

========== PHẦN 2: SO SÁNH ==========

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|----------|-------------|-------------|
| Dễ hiểu | Tốt | Tốt |
| Lượng code | Nhiều | Ít |
| Kiểm soát lỗi | Trung bình | Tốt |
| Cấu trúc dữ liệu | Chưa rõ | Rõ ràng |

Lựa chọn:
Chọn giải pháp 2 vì ít code, dễ mở rộng và FastAPI hỗ trợ validate tự động.
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

# Giả lập cơ sở dữ liệu
students = [
    {
        "full_name": "Existing User",
        "email": "existing@gmail.com",
        "age": 21,
        "course": "python",
        "phone": "0988888888"
    }
]


class Student(BaseModel):
    full_name: str = Field(
        ...,
        min_length=3,
        description="Họ tên học viên"
    )

    email: EmailStr

    age: int

    course: str

    phone: str


@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: Student):

    # Kiểm tra email trùng
    for s in students:
        if s["email"] == student.email:
            raise HTTPException(
                status_code=400,
                detail="Email đã tồn tại trong hệ thống"
            )

    students.append(student.model_dump())

    return {
        "message": "Đăng ký học viên thành công",
        "student": student
    }   
