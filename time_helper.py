from datetime import datetime, timedelta

def calculate_eta(flights):
    """Chức năng 3: Tính toán ETA"""
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    target_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    found_flight = next((f for f in flights if f['flight_id'] == target_id), None)
    
    if found_flight:
        dep_time = datetime.strptime(found_flight['depart_time'], "%Y-%m-%d %H:%M:%S")
        # Tính ETA bằng cách cộng số phút bay
        eta = dep_time + timedelta(minutes=found_flight['duration_min'])
        
        print(f"-> Chuyến bay {target_id} cất cánh lúc: {found_flight['depart_time']}")
        print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        print(f"[Lỗi] Không tìm thấy chuyến bay {target_id}!")