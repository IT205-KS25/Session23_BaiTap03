"""
Package utils - Module file_helper.py
Chức năng 4: Khởi tạo thư mục lưu trữ log hệ thống.
"""

import os

LOG_DIR = "aviation_logs"


def create_log_folder() -> None:
    """
    Tạo thư mục aviation_logs nếu chưa tồn tại.
    Dùng os.path.exists() kiểm tra trước để tránh FileExistsError
    khi chạy lần thứ 2 (Bẫy 3).
    """
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    if not os.path.exists(LOG_DIR):
        print(f"[SYSTEM] Thư mục '{LOG_DIR}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(LOG_DIR)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print(f"[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo.")