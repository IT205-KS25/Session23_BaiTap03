"""
Package core - Module manager.py
Chức năng 2: Tiếp nhận và thêm chuyến bay mới vào hệ thống.
"""

from datetime import datetime


def check_duplicate_id(flight_id: str, flight_list: list) -> bool:
    """
    Kiểm tra mã chuyến bay có trùng với danh sách hiện tại không.
    Chuẩn hóa bằng .strip().upper() trước khi so sánh để tránh
    sai lệch do khoảng trắng hoặc chữ thường/hoa.

    Returns:
        True nếu đã tồn tại (trùng), False nếu chưa có.
    """
    normalized_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == normalized_id:
            return True
    return False


def add_new_flight(flight_list: list) -> None:
    """
    Nhận thông tin chuyến bay mới từ bàn phím, kiểm tra trùng mã
    và bẫy lỗi định dạng thời gian trước khi thêm vào danh sách.
    """
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")

    raw_id     = input("Nhập mã chuyến bay: ")
    flight_id  = raw_id.strip().upper()

    # Bẫy 1: Trùng mã chuyến bay
    if check_duplicate_id(flight_id, flight_list):
        print(f">> Lỗi: Mã chuyến bay '{flight_id}' đã tồn tại trong hệ thống!")
        return

    try:
        passengers   = int(input("Nhập số lượng hành khách: "))
        depart_input = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")

        # Bẫy 2: Sai định dạng ngày tháng — strptime ném ValueError nếu sai
        datetime.strptime(depart_input, "%Y-%m-%d %H:%M:%S")

        duration_min = int(input("Nhập số phút bay: "))

    except ValueError:
        print(">> Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    new_flight = {
        "flight_id":    flight_id,
        "passengers":   passengers,
        "depart_time":  depart_input,
        "duration_min": duration_min,
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id} thành công!")