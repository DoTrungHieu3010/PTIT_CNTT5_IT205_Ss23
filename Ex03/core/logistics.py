import math

def display_flights(flight_list):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list, start=1):
        backup_water = math.ceil(flight["passengers"] / 10)
        
        print(f"{index}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {backup_water} thùng nước.")