import math

def display_logistics(flights):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i, flight in enumerate(flights, 1):
        boxes = math.ceil(flight["passengers"] / 10)
        print(f"{i}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {boxes} thùng nước.")