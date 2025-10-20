# student_manager.py
# Danh sách để lưu thông tin các sinh viên
# Mỗi sinh viên là một dictionary.
student_list = []

def add_student(name, year_of_birth, address):
    """
    - Tạo một dictionary để lưu thông tin sinh viên.
    - Thêm dictionary đó vào danh sách `student_list`.
    - In ra thông báo "Da them sinh vien <ten> thanh cong."
    """
    student = {
        "name": name,
        "year_of_birth": year_of_birth,
        "address": address
    }
    student_list.append(student)
    print(f"Da them sinh vien {name} thanh cong.")
    student_list = [
    {"name": "Hoang Van Ah", "year_of_birth": 2005, "address": "Da Lat"},
    {"name": "Vo Thi Bao", "year_of_birth": 2002, "address": "Quang Tri"},
    {"name": "Le Van Hoa", "year_of_birth": 2004, "address": "Hue"}
]

def print_student_list():
    """
    - In ra tiêu đề "--- DANH SACH SINH VIEN ---".
    - Nếu danh sách trống, in ra "Danh sach trong.".
    - Nếu không, in từng sinh viên theo định dạng:
      " - Ten: [Họ tên], Nam sinh: [Năm sinh], Dia chi: [Địa chỉ]"
    """
    print("--- DANH SACH SINH VIEN ---")
    if not student_list:
        print("Danh sach trong.")
    else:
        for s in student_list:
            print(f" - Ten: {s['name']}, Nam sinh: {s['year_of_birth']}, Dia chi: {s['address']}")
            student_list = [
    {"name": "Hoang Van Ah", "year_of_birth": 2005, "address": "Da Lat"},
    {"name": "Vo Thi Bao", "year_of_birth": 2002, "address": "Quang Tri"},
    {"name": "Le Van Hoa", "year_of_birth": 2004, "address": "Hue"}
]

def search_student(search_name):
    """
    - In ra tiêu đề "--- KET QUA TIM KIEM ---".
    - Tìm tất cả sinh viên có tên chứa search_name (không phân biệt hoa/thường).
    - In kết quả, hoặc thông báo nếu không có.
    """
    print("--- KET QUA TIM KIEM ---")
    found = False
    for s in student_list:
        if search_name.lower() in s["name"].lower():
            print(f" - Ten: {s['name']}, Nam sinh: {s['year_of_birth']}, Dia chi: {s['address']}")
            found = True
    if not found:
        print("Khong tim thay sinh vien nao.")
        # --- Phần thực thi chính để kiểm tra ---
# Sinh viên không cần chỉnh sửa phần này.
if __name__ == "__main__":
    print("--- CHUONG TRINH QUAN LY SINH VIEN ---")
    
    # Yêu cầu 1: Thêm sinh viên
    print("\n1. Them sinh vien:")
    add_student("Hoang Van Ah", 2005, "Da Lat")
    add_student("Vo Thi Bao", 2002, "Quang Tri")
    add_student("Le Van Hoa", 2004, "Hue")

    # Yêu cầu 2: In danh sách
    print("\n2. In danh sach sinh vien:")
    print_student_list()

    # Yêu cầu 3: Tìm kiếm
    print("\n3. Tim kiem sinh vien theo ten 'Anh':")
    search_student("Anh")
    
    print("\nTim kiem sinh vien theo ten 'Dung':")
    search_student("Dung")