def normalize_student_names(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")

    for student in records:
        name = student["name"].strip()
        name = " ".join(name.split())
        name = name.title()
        student["name"] = name

        print(f'{student["student_id"]}: {name}')

    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")