import math

def calculate_disk_block(size_bytes: int, block_size: int = 4086) -> int:
    """
    Tính chính xác số lương khối ỗ đĩa (block) chiếm dụng bằng cách lam tròn lên.
    """
    if size_bytes <= 0:
        return 0
    return math.ceil(size_bytes / block_size)