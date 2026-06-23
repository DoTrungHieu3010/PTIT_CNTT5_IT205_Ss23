def normalize_student_names(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for student in records:
        raw_name = student["name"]
        clean_name = " ".join(raw_name.split()).title()
        student["name"] = clean_name
        print(f"{student['student_id']}: {clean_name}")
        
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")