from storager import calculate_disk_blocks
from core import safe_create_dir
from analytics import parse_and_inspect_date

def main():
    # Danh sách dữ liệu thô đầu vào từ phòng hậu kỳ
    raw_files = [
        {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
        {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Lỗi ngày ảo
        {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
    ]

    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)

    success_count = 0
    total_files = len(raw_files)

    for file_info in raw_files:
        filename = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_at = file_info["upload_at"]
        
        print(f"[TỆP TIN: {filename}]")
        
        try:
            # 1. Kiểm tra tính hợp lệ của ngày tháng trước khi xử lý vật lý
            parsed_date = parse_and_inspect_date(upload_at)
            
            # 2. Tính toán không gian đĩa tối ưu bằng hàm chuẩn
            allocated_blocks = calculate_disk_blocks(size_bytes)
            
            # 3. Phân loại định dạng tệp tin (Video/Audio) dựa trên phần mở rộng
            file_extension = filename.split(".")[-1].lower()
            category = "video" if file_extension in ["mp4", "mkv", "mov"] else "audio"
            
            # 4. Tạo thư mục lưu trữ an toàn theo cấu trúc: media_vault/năm/phân_loại
            target_directory = f"media_vault/{parsed_date.year}/{category}"
            safe_create_dir(target_directory)
            
            # Khởi tạo thông tin thành công ra console
            print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
            print(f" + Số khối phân vùng (4KB Block): {allocated_blocks} Blocks")
            print(f" + Trạng thái phân loại: HỢP LỆ (Lưu trữ vào thư mục '{category}')")
            
            success_count += 1

        except ValueError:
            # Bẫy lỗi nhập sai ngày tháng (ví dụ ngày 31 tháng 6)
            print(f" + Trạng thái phân loại: THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)")
        
        print()  # Tạo dòng trống giữa các file cho dễ nhìn

    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()