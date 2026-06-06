students = [
    {
        "id": "SV001",
        "student_name": "Nguyen Van A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry_score": 9.0,
        "avg_score": 8.17,
        "academic_ranking": "Giỏi"
    },
    {
        "id": "SV002",
        "student_name": "Tran Thi B",
        "math_score": 6.5,
        "physics_score": 6.0,
        "chemistry_score": 7.0,
        "avg_score": 6.50,
        "academic_ranking": "Khá"
    },
    {
        "id": "SV003",
        "student_name": "Le Van C",
        "math_score": 5.0,
        "physics_score": 5.5,
        "chemistry_score": 6.0,
        "avg_score": 5.50,
        "academic_ranking": "Trung Bình"
    }
]

def display_student(student_list):
    if len(student_list) == 0:
        print("Danh sách sinh viên hiện đang trống")
        return
    print(f"{'ID':<10} | {'Tên SV':<20} | {'Toán':<5} | {'Lý':<5} | {'Hóa':<5} | {'ĐTB':<5} | {'Xếp loại':<10}")
    print('------------------------------------------------------------------------------')
    
    for student in student_list:
        print(f"{student['id']:<10} | {student['student_name']:<20} | {student['math_score']:<5} | {student['physics_score']:<5} | {student['chemistry_score']:<5} | {student['avg_score']:<5} | {student['academic_ranking']:<10} ")

def check_id(student_list, student_id):
    for student in student_list:
        if student["id"] == student_id:
            return True

    return False

def add_student(student_list):
    student_id = input("Nhập mã sinh viên: ").strip()
    if student_id == "":
        print('Mã sinh viên không được để trống')
        return
    



while True:
    print('''
============ DANH SÁCH SINH VIÊN ============
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên 
5. Tìm kiếm sinh viên
6. Thống kê điểm trung bình
7. Phân loại học lực
8. Thoát
''')
    choice = int(input("Nhập lựa chọn của bạn (1-8): "))
    match choice:
        case 1:
            display_student(students)
        case 8:
            print("Thoát chương trình")
            break
        case _:
            print("Lỗi không hợp lệ. Vui lòng nhập lại")