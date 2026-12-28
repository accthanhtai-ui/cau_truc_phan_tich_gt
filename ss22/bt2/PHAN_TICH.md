# PHÂN TÍCH – BT2: VINASUN FARE CLI

## 1. Dữ liệu và quy tắc

Quãng đường được lưu bằng số nguyên phần mười km: `12.5 km` → `125`. `LIMITS = [10, 100, 300]` tương ứng 1.0, 10.0 và 30.0 km. Ngưỡng thuộc bậc dưới: đúng 1.0 km vẫn là bậc 1; đúng 10.0 km vẫn là bậc 2; đúng 30.0 km vẫn là bậc 3.

Đơn giá xe 4 chỗ được dùng theo số liệu đề cung cấp: `[12000, 15800, 13600, 11000]` đồng/km. Đề được gửi chưa nêu cụ thể bốn đơn giá xe 7 chỗ; trong code đã đặt bộ cấu hình mặc định `[14000, 16900, 14600, 12000]` để chương trình chạy được. Nếu tài liệu lớp có bảng xe 7 chỗ chính thức, chỉ cần thay `RATES[7]` trong `cuoc_taxi.py`.

## 2. Input/Output từng chức năng

| Chức năng | Input | Output / lỗi |
|---|---|---|
| 1. Xem bảng cước | Không | In 4 ngưỡng và đơn giá của xe đang chọn. |
| 2. Chọn xe | `4` hoặc `7` | In `Đang tính cho xe <4/7> chỗ`; sai thì `Lỗi: Loại xe phải là 4 hoặc 7`. Mặc định ban đầu là xe 4 chỗ. |
| 3. Tính một chuyến | Chuỗi km | In `<km> km \| bậc <b> \| <cước>`. Chuỗi sai báo lỗi quãng đường, không tính. |
| 4. Tính nhiều chuyến | Các chuỗi km phân cách `;` | Tất cả hợp lệ thì in từng chuyến và tổng. Nếu một chuyến sai, chỉ in lỗi `Chuyến thứ k: ...`, không in kết quả/tổng. Rỗng báo `Chưa nhập chuyến nào`. |
| 5. Thoát | `5` | Kết thúc chương trình. |

Luồng: khởi tạo xe 4 chỗ → hiện menu → nhận lựa chọn → gọi nghiệp vụ → bắt lỗi và in sau `Lỗi:` → quay lại menu. Hàm nghiệp vụ không gọi `input()` hoặc `print()`.

## 3. Chọn bisect và bảng bậc

Chọn `bisect_left(LIMITS, distance_tenths) + 1`. `bisect_left` trả về vị trí trước ngưỡng bằng nó, nên giá trị đúng ngưỡng vẫn nằm ở bậc phía dưới.

| Quãng đường | Đơn vị phần mười | `bisect_left` | `bisect_right` | Bậc đúng |
|---:|---:|---:|---:|---:|
| 1.0 km | 10 | 0 | 1 | 1 |
| 1.1 km | 11 | 1 | 1 | 2 |
| 10.0 km | 100 | 1 | 2 | 2 |
| 10.1 km | 101 | 2 | 2 | 3 |
| 30.0 km | 300 | 2 | 3 | 3 |
| 30.1 km | 301 | 3 | 3 | 4 |

Dùng `bisect_right` sẽ đẩy giá trị bằng ngưỡng sang bậc tiếp theo, trái quy tắc “đến ngưỡng” của đề.

## 4. Tính cước lũy tiến và chạy tay 12.5 km

Với 12.5 km (125 phần mười):
- Bậc 1: 1.0 km × 12.000 = 12.000đ.
- Bậc 2: 9.0 km × 15.800 = 142.200đ.
- Bậc 3: 2.5 km × 13.600 = 34.000đ.
- Tổng: 12.000 + 142.200 + 34.000 = **188.200đ**, bậc cuối là bậc 3.

Code tính số phần mười ở từng đoạn rồi nhân đơn giá, cuối cùng chia 10. Lưu số nguyên phần mười tránh sai số nhị phân của `float` (ví dụ số thập phân 0.1 không biểu diễn chính xác trong hệ nhị phân), đồng thời kiểm tra được tối đa một chữ số thập phân.

Các chuỗi `0`, `1000`, `12.55`, `1,5`, `5.`, chữ và giá trị ngoài 0.1–999.9 đều bị từ chối. Danh sách nhiều chuyến được phân tích và xác thực hết trước khi trả kết quả, vì vậy một chuyến sai không làm lộ ra các dòng tính dở dang.

## 5. Thêm bậc và độ phức tạp

Khi thêm một bậc mới, cập nhật danh sách ngưỡng `LIMITS`, thêm đơn giá tương ứng vào từng danh sách trong `RATES`, đồng thời cập nhật công thức phân đoạn cước trong `calculate_fare` và nhãn hiển thị bảng cước. Với chuỗi `if/elif`, phải sửa chuỗi điều kiện tra bậc; dùng bisect giúp phần tra bậc chỉ phụ thuộc vào danh sách ngưỡng đã sắp xếp.

`bisect_left` tra bậc có thời gian `O(log m)` với `m` là số ngưỡng; bộ nhớ phụ `O(1)`. Tính cước với số bậc cố định hiện tại là `O(1)`. Tính `n` chuyến là `O(n)`; phù hợp xử lý 100.000 chuyến.
