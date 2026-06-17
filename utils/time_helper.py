from datetime import datetime, timedelta

def calculate_eta(flights):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    target_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    for flight in flights:
        if flight["flight_id"].upper() == target_id:
            depart_dt = datetime.strptime(flight["depart_time"], "%Y-%m-%d %H:%M:%S")
            eta_dt = depart_dt + timedelta(minutes=flight["duration_min"])
            
            print(f"-> Chuyến bay {target_id} cất cánh lúc: {flight['depart_time']}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_dt.strftime('%Y-%m-%d %H:%M:%S')}")
            return
            
    print(f"Lỗi: Không tìm thấy mã chuyến bay {target_id}.")