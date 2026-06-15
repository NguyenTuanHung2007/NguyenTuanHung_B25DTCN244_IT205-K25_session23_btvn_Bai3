import math

def display_logistics(flights):
    """Chức năng 1: Thống kê hậu cần"""
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flights:
        print("Hiện không có chuyến bay nào trong hệ thống.")
        return

    for i, f in enumerate(flights, 1):
        # Tính số thùng nước: passengers / 10, làm tròn lên
        water_boxes = math.ceil(f['passengers'] / 10)
        print(f"{i}. Mã: {f['flight_id']} | Khởi hành: {f['depart_time']} | "
              f"Số khách: {f['passengers']:<3} | Dự phòng: {water_boxes} thùng nước.")