from datetime import datetime
from core.logistics import display_flights
from core.manager import check_duplicate_id
from utils.time_helper import calculate_eta
from utils.file_helper import initialize_log_directory

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print(" Lỗi: Vui lòng nhập số từ 1 đến 5!")
            continue
            
        if choice == 1:
            display_flights(flights)
            
        elif choice == 2:
            print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
            flight_id = input("Nhập mã chuyến bay: ")
            
            if check_duplicate_id(flight_id, flights) == True:
                print(" Lỗi: Mã chuyến bay đã tồn tại trên hệ thống!")
                continue
                
            try:
                passengers = int(input("Nhập số lượng hành khách: "))
                depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
                
                datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
                
                duration_min = int(input("Nhập số phút bay: "))
                
                new_flight = {
                    "flight_id": flight_id.strip().upper(),
                    "passengers": passengers,
                    "depart_time": depart_time,
                    "duration_min": duration_min
                }
                flights.append(new_flight)
                print(f">> Thêm chuyến bay {new_flight['flight_id']} thành công!")
                
            except ValueError:
                print(" Sai định dạng thời gian hoặc dữ liệu số! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
                
        elif choice == 3:
            print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
            search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
            
            found = False
            for f in flights:
                if f["flight_id"] == search_id:
                    found = True
                    eta_result = calculate_eta(f["depart_time"], f["duration_min"])
                    print(f"-> Chuyến bay {f['flight_id']} cất cánh lúc: {f['depart_time']}")
                    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_result.strftime('%Y-%m-%d %H:%M:%S')}")
                    break
            if found == False:
                print("Không tìm thấy mã chuyến bay này!")
                
        elif choice == 4:
            initialize_log_directory()
            
        elif choice == 5:
            print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5.")

if __name__ == "__main__":
    main()