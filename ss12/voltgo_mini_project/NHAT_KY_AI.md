# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini | (Dán link chia sẻ cuộc trò chuyện này của bạn) | Hỗ trợ triển khai Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`), phản biện `ai_thong_ke.py` và rà soát các trường hợp biên. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` → trả về `35`; `[]` → trả về `0`. | Hàm hoạt động chính xác, không làm thay đổi dữ liệu gốc và đạt độ phức tạp tối ưu $O(n)$. |
| ai_bo_phien_xong | Sửa (viết lại thành `bo_phien_xong`) | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}]` → `ai_bo_phien_xong` trả về sai còn sót `"51K-222.22"` và làm hỏng list gốc. | Xóa phần tử trên list đang duyệt làm trượt chỉ số và vi phạm yêu cầu không được sửa danh sách đầu vào; bản sửa tạo list mới chỉ mất $O(n)$. |
| ai_dem_luot | Sửa (nếu tối ưu hiệu năng) / Giữ (nếu dữ liệu nhỏ) | `["51K-111.11", "30A-222.22", "51K-111.11"]` → `[("51K-111.11", 2), ("30A-222.22", 1)]`. | Kết quả đúng yêu cầu giữ thứ tự xuất hiện đầu tiên nhưng tốn $O(n^2)$ do gọi `.count()` lặp lại; có thể sửa để chạy nhanh hơn trên dữ liệu lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã AI gợi ý ban đầu (ở hàm `TramSac.xe_den`):** AI gợi ý kiểm tra phần trăm pin bằng `pin = int(pin_text)` và kiểm tra `0 <= pin <= 100`.
- **Lỗi / chưa đủ:** Khi truyền giá trị kiểu `bool` như `True` hoặc `False` (trong Python `isinstance(True, int)` là `True` và `int(True) == 1`), hoặc chuỗi có khoảng trắng rỗng `""`, code ban đầu chấp nhận `True` là `1%` pin thay vì báo lỗi `ValueError("Pin phải là số nguyên từ 0 đến 100")`.
- **Dữ liệu thử làm lộ lỗi:** `tram.xe_den("51K-123.45", True)` và `tram.xe_den("51K-123.45", "   ")`.
- **Cách sửa:** Bổ sung kiểm tra `if isinstance(pin_text, bool): raise ValueError("Pin phải là số nguyên từ 0 đến 100")` và ép kiểu qua chuỗi đã `.strip()` trước khi gọi `int()`.
