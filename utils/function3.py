"""
Package utils - Module time_helper.py
Chức năng 3: Tính thời gian hạ cánh dự kiến (ETA).
"""

from datetime import datetime, timedelta


def calculate_eta(flight_list: list) -> None:
    """
    Nhận mã chuyến bay từ bàn phím, tìm trong danh sách và
    tính ETA = depart_time + timedelta(minutes=duration_min).
    """
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    # Tìm chuyến bay trong danh sách
    found_flight = None
    for flight in flight_list:
        if flight["flight_id"] == flight_id:
            found_flight = flight
            break

    if found_flight is None:
        print(f">> Không tìm thấy chuyến bay '{flight_id}' trong hệ thống.")
        return

    depart_time = datetime.strptime(found_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    eta         = depart_time + timedelta(minutes=found_flight["duration_min"])

    print(f"-> Chuyến bay {flight_id} cất cánh lúc: {depart_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")