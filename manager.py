from datetime import datetime

def check_duplicate_id(flight_id, flights):
    """Kiểm tra trùng mã chuyến bay (chuẩn hóa dữ liệu)"""
    clean_id = flight_id.strip().upper()
    for f in flights:
        if f['flight_id'] == clean_id:
            return True
    return False

def add_new_flight(flights):
    """Chức năng 2: Tiếp nhận chuyến bay mới"""
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    fid = input("Nhập mã chuyến bay: ").strip().upper()
    if check_duplicate_id(fid, flights):
        print(f"[Lỗi] Mã chuyến bay {fid} đã tồn tại!")
        return

    try:
        pax = int(input("Nhập số lượng hành khách: "))
        dep_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        # Bẫy lỗi 2: Kiểm tra định dạng ngày tháng
        datetime.strptime(dep_time_str, "%Y-%m-%d %H:%M:%S")
        
        duration = int(input("Nhập số phút bay: "))

        new_flight = {
            "flight_id": fid,
            "passengers": pax,
            "depart_time": dep_time_str,
            "duration_min": duration
        }
        flights.append(new_flight)
        print(f">> Thêm chuyến bay {fid} thành công!")

    except ValueError:
        print("[Lỗi] Sai định dạng dữ liệu (Số lượng/Thời gian)! Vui lòng thao tác lại.")