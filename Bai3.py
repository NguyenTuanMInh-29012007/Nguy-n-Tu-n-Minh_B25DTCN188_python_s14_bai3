student_list = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

# case 1
def display_students(student_list):
    if student_list == []:
        print("Danh sách học viên hiện đang trống!")
    else:
        print("-------------- DANH SÁCH SINH VIÊN --------------")
        print(f"{'MÃ ID':<15} | {'Tên sinh viên':<20} | {'Điểm Toán':<13} | {'Điểm Anh':<7}")
        print("-"*70)
        for index, value in enumerate(student_list, start=1):
            print(f"{index}. Mã: {value['student_id']:<8} | Tên: {value['name']:<15} | Toán: {value['math_score']:<7} | Anh: {value['english_score']}")

        print("-"*70)

# case 2
def validate_score():
    math_score = input("Nhập điểm toán: ")
    while float(math_score) < 0 or float(math_score) > 10:
        math_score = input("Điểm Toán nhập không hợp lệ! Vui lòng nhập lại (0-10): ")
    math_score = float(math_score)

    english_score = input("Nhập điểm toán: ")
    while float(english_score) < 0 or float(english_score) > 10:
        english_score = input("Điểm Anh nhập không hợp lệ! Vui lòng nhập lại (0-10): ")
    english_score = float(english_score)
    
    return math_score, english_score



def add_student(student_list):
    student_id = input("Nhập MÃ học viên: ").strip().upper()
    while student_id == "":
        student_id = input("Mã không được để trống! Vui lòng nhập lại: ")

    name = input("Nhập Tên sinh viên: ").strip().title()
    while name == "":
        name = input("Tên không được để trống! Vui lòng nhập lại: ")

    math_score, english_score = validate_score()

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }

    student_list.append(new_student)

    print(f"Chúc mừng bạn đã thêm thành công {name} vào danh sách")




# case 3:
def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student['student_id'] == student_id:
            return student
    
    return None



def update_score(student_list):
    student_id = input("Nhập MÃ học viên: ").strip().upper()
    while student_id == "":
        student_id = input("Mã không được để trống! Vui lòng nhập lại: ")

    student = find_student_by_id(student_list, student_id)

    if student != None:
        print(f"Tìm thấy học viên: {student['name']} - Mã: {student['student_id']}")

        new_math, new_english = validate_score()

        student['math_score'] = new_math
        student['english_score'] = new_english

        print("Cập nhật thành công!")
    else:
        print(f"Không tìm thấy mã [{student_id}] bạn vừa nhập!")



# case 4
def  get_rank(average_score):
    if average_score >= 8:
        return 'Giỏi'
    elif 6.5 <= average_score <8:
        return 'Khá'
    elif 5 <= average_score < 6.5:
        return 'Trung bình'
    else:
        return 'Yếu'


def evaluate_students(student_list):
    for student in student_list:
        avg_score = (student['math_score'] + student['english_score']) / 2
        rank = get_rank(avg_score)

        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg_score} | Xếp loại: {rank}")

while True:
    choice = input("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
        1. Hiển thị danh sách học viên
        2. Thêm học viên mới
        3. Cập nhật điểm thi theo mã học viên
        4. Đánh giá học lực của toàn bộ học viên
        5. Thoát chương trình
        Mời bạn nhập lựa chọn: """)
    
    match choice:
        case "1":
            display_students(student_list)
        case "2":
            add_student(student_list)
        case "3":
            update_score(student_list)
        case "4":
            evaluate_students(student_list)
        case "5":
            print("Thoát chương trình...")
            break
        case _:
            print("Lựa chọn của bạn không hợp lệ! Vui lòng nhập (1-5): ")