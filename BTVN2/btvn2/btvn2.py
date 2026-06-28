from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]

@app.get("/students")
def get_students():
    return students
# Endpoint hiện tại là /student, dùng để xử lý yêu cầu GET.
# Vì trong code chỉ có endpoint /student, còn người dùng gọi /students. Hai đường dẫn khác nhau nên FastAPI không tìm thấy API.
# Vì bài yêu cầu lấy danh sách sinh viên, nên nên dùng /students để thể hiện trả về nhiều sinh viên.
# Vì chỉ trả về một sinh viên đầu tiên, trong khi yêu cầu là trả về toàn bộ danh sách sinh viên.
# Nên sử dụng GET /students để trả về toàn bộ danh sách sinh viên.