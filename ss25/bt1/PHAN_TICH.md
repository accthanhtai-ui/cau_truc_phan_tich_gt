# PHÂN TÍCH BT1 – ĐO HIỆU NĂNG

## 1. Phân tích lỗi

- Với `n = 1000`, `scan_catalog` không bị làm chậm tốn `0.002 * 1000 / 1000 = 0.002` giây = **2 ms**. `load_catalog` tốn `0.05 * 1000 / 1000 = 0.05` giây = **50 ms**.
- Mã cũ đặt cả `make_input(n)` và `func(data)` giữa hai lần đọc đồng hồ. Vì vậy số đo gồm cả thời gian tạo dữ liệu (50 ms) và thời gian hàm xử lý, cộng nhiễu.
- Dòng `data = make_input(n)` phải nằm trước `start = clock()`. Đặt ngoài vùng bấm giờ là bước B1; vùng bấm giờ chỉ được chứa lời gọi `func(data)` theo B2.
- Mã cũ gọi `make_input(n)` bên trong vòng `for range(repeat)`, tức gọi thừa `repeat - 1` lần cho mỗi kích thước (với `repeat=5` là **4 lần thừa**).
- Mã cũ khởi tạo `best = 0` và dùng `if elapsed > best`, nên giữ lần **lớn nhất**. Lần lớn nhất thường bị nhiễu máy làm chậm, không đại diện cho chi phí tối thiểu ổn định của hàm. Sửa thành `best = float("inf")` và `if elapsed < best`.
- Đồng hồ trả giây, trong khi bảng cần mili giây. Phải đổi bằng `elapsed * 1000`; thiếu phép nhân 1000 nên số hiển thị nhỏ hơn 1000 lần.
- Bảng đúng sau sửa:

| n | Thời gian |
|---:|---:|
| 1000 | 2.000 ms |
| 2000 | 4.000 ms |
| 4000 | 8.000 ms |
| 8000 | 16.000 ms |

Với mỗi kích thước, `repeat=5` dùng đủ năm phần tử của `NOISE`, nên lần có nhiễu `0.0` được giữ. Cụ thể: ở n=1000 là lần thứ 2 toàn cục; n=2000 là lần thứ 7; n=4000 là lần thứ 12; n=8000 là lần thứ 17. Đây là lần thứ hai trong nhóm năm lần tương ứng. Thời gian nhỏ nhất lần lượt là 2, 4, 8, 16 ms.

## 2. Vì sao truyền `clock`

Cho phép tiêm đồng hồ giúp kiểm thử xác định, không phụ thuộc tốc độ máy thật hoặc thời điểm chạy. Test có thể dùng đồng hồ giả lập để tạo thời gian trôi theo kịch bản, kiểm tra chính xác kết quả, không phải chờ thật và tránh số đo dao động.

## 3. Năm bộ thử bổ sung

Các bộ thử được cài trong `test_do_hieu_nang.py` và chạy được bằng `pytest -q`.

1. `repeat=1`: hàm được gọi đúng một lần, một bộ dữ liệu được tạo một lần; kết quả thời gian bằng thời gian hàm.
2. `sizes=[]`: không tạo dữ liệu, không gọi hàm; kết quả `[]`.
3. Lần chậm nhất nằm đầu: chọn thời gian nhỏ nhất ở lần sau, không giữ lần đầu.
4. Lần chậm nhất nằm cuối: vẫn chọn lần nhanh nhất ở đầu, không bị lần cuối làm sai số.
5. `make_input` rất chậm: thời gian tạo dữ liệu không được tính; số đo chỉ gồm thời gian `func`.

Kết quả tự chạy: `7 passed` (xem bộ test đi kèm; bao gồm năm tình huống trên và hai kiểm tra bổ sung về tạo dữ liệu một lần, đổi giây sang mili giây).
