from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    for flight in flight_list:
        if flight["flight_id"].upper() == flight_id:
            return True
    return False

def add_new_flight(flights):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    
    if check_duplicate_id(flight_id, flights):
        print(f"Lỗi: Mã chuyến bay {flight_id} đã tồn tại trong hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        
        datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        
        duration = int(input("Nhập số phút bay: "))
        
        flights.append({
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time_str,
            "duration_min": duration
        })
        print(f">> Thêm chuyến bay {flight_id} thành công!")
    except ValueError as e:
        if "time data" in str(e):
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        else:
            print("Lỗi dữ liệu đầu vào. Số khách và số phút bay phải là số nguyên!")