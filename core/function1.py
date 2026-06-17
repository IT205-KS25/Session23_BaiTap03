"""
Package core - Module logistics.py
Chức năng 1: Hiển thị lịch trình và thống kê hậu cần.
"""

# Import tường minh: chỉ lấy đúng hàm ceil cần dùng.
# Tránh "from math import *" để không ghi đè các biến trùng tên
# trong namespace như 'log', 'inf', 'floor' nếu có.
from math import ceil


def display_flight_schedule(flight_list: list) -> None:
    """
    Duyệt danh sách chuyến bay, in lịch trình và tính số thùng nước
    dự phòng theo quy tắc: cứ 10 hành khách cần 1 thùng, làm tròn lên.
    """
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list, start=1):
        water_crates = ceil(flight["passengers"] / 10)
        print(
            f"{index}. Mã: {flight['flight_id']} | "
            f"Khởi hành: {flight['depart_time']} | "
            f"Số khách: {flight['passengers']:<3} | "
            f"Dự phòng: {water_crates} thùng nước."
        )