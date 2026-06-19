import os
def safe_create_dir(path: str) -> None:
    """
    Tạo thư mục một cách an toàn (bao gồm cả thư mục lồng nhau).
    Không gây lỗi nếu thư mục đã tồn tại
    """

    os.makedirs(path, exist_ok=True)