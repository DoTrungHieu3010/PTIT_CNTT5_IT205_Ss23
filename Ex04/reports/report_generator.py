from datetime import datetime
from colorama import Fore, Style, init
from utils.score_utils import calculate_average, classify_student

# Khởi tạo colorama để hiển thị màu sắc an toàn trên mọi hệ điều hành
init(autoreset=True)

def display_student_scores(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        avg = calculate_average(student["scores"])
        rank = classify_student(avg)
        print(f"{index}. [{student['student_id']}] {student['name']:<15} | Điểm: {student['scores']} | ĐTB: {avg:.2f} - {rank}")
    print("-" * 33)

def export_learning_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    total_students = len(records)
    passed_students = 0
    failed_students = 0
    
    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed_students += 1
        else:
            failed_students += 1
            
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {failed_students}")
    
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write("===== BÁO CÁO HỌC TẬP RIKKEI ACADEMY =====\n")
        f.write(f"Thời gian tạo báo cáo: {current_time}\n")
        f.write(f"Tổng số sinh viên: {total_students}\n")
        f.write(f"Số sinh viên đạt yêu cầu: {passed_students}\n")
        f.write(f"Số sinh viên cần cải thiện: {failed_students}\n")
        f.write("==========================================\n")
        
    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt" + Style.RESET_ALL)