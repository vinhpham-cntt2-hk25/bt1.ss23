from datetime import datetime

def parse_and_inspect_date(date_str: str) -> datetime:
    """
    Chuyển đổi chuỗi ngày tháng sang đối tượng datetime.
    Bẫy lỗi nghiêm ngặt nếu biên tập viên nhập sai logic ngày (vd: 31/06).
    Trả về đối tượng datetime nếu hợp lệ, ngược lại raise ValueError để xử lý ở main.
    """
    return datetime.strptime(date_str, "%Y-%m-%d")