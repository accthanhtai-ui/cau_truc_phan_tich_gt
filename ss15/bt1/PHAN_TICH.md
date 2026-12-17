# PHAN_TICH – BT1: Bộ nhớ đệm báo giá

## 1. Chạy tay bốn lần hỏi giá đầu tiên của mã cũ

Mã cũ dùng `key = int(distance_km)`, nên cả ba quãng đường 5.2, 5.8 và 5.24 đều có khóa `5`. Khóa cũng không chứa loại xe.

| Lần hỏi | Lời gọi | Khóa cũ | Gọi dịch vụ? | `_cache` sau lần hỏi |
|---|---|---:|---|---|
| 1 | `quote(5.2, "Bike")` | `5` | Có, giá 35400 | `{5: 35400}` |
| 2 | `quote(5.2, "Car")` | `5` | Không, lấy giá đã lưu | `{5: 35400}` |
| 3 | `quote(5.8, "Bike")` | `5` | Không, lấy giá đã lưu | `{5: 35400}` |
| 4 | `quote(5.24, "Bike")` | `5` | Không, lấy giá đã lưu | `{5: 35400}` |

Đây là lý do kết quả cũ chỉ gọi dịch vụ một lần và trả cùng một giá cho tất cả yêu cầu.

## 2. Vì sao khóa phải có loại xe? Vì sao không dùng list?

Giá phụ thuộc vào cả quãng đường và loại xe. Nếu khóa chỉ là số nguyên quãng đường thì `Bike` và `Car` cùng quãng đường bị xem là một yêu cầu. Khóa đúng là tuple `(round(distance_km, 1), vehicle)`, ví dụ `(5.2, "Bike")` và `(5.2, "Car")` là hai khóa khác nhau.

Không dùng `[quãng đường, loại xe]` vì list là mutable và không hashable; dùng list làm khóa dict sẽ gây `TypeError: unhashable type: 'list'`. Tuple chứa các phần tử hashable như `float` và `str` thì dùng được làm khóa.

## 3. `int(distance_km)` và `round(distance_km, 1)`

| Quãng đường | `int(...)` | `round(..., 1)` |
|---:|---:|---:|
| 5.2 | 5 | 5.2 |
| 5.24 | 5 | 5.2 |
| 5.8 | 5 | 5.8 |
| 5.25 | 5 | 5.2 |

Với `int`, cả bốn giá trị cùng khóa `5`. Với `round`, 5.2, 5.24 và 5.25 cùng làm tròn thành 5.2; 5.8 thành khóa 5.8. Python dùng quy tắc làm tròn số hòa về số chẵn; vì vậy `round(5.25, 1)` cho 5.2.

## 4. Vì sao dịch vụ cũng nhận quãng đường đã làm tròn?

Đặc tả yêu cầu cả khóa và đầu vào dịch vụ đều dùng quãng đường đã làm tròn. Nếu khóa làm tròn nhưng dịch vụ nhận quãng đường gốc, giá được lưu sẽ phụ thuộc vào yêu cầu nào đến trước.

Ví dụ 5.21 km và 5.24 km đều có khóa 5.2:
- Hỏi 5.21 trước: dịch vụ tính theo 5.21 và lưu giá đó; lần hỏi 5.24 nhận giá của 5.21.
- Hỏi 5.24 trước: dịch vụ tính theo 5.24 và lưu giá đó; lần hỏi 5.21 nhận giá của 5.24.

Như vậy cùng khóa 5.2 nhưng giá lưu có thể khác theo thứ tự hỏi. Truyền `rounded_distance` vào `price()` loại bỏ sự phụ thuộc này.

## 5. Lỗi `self._cache.clear`

`self._cache.clear` chỉ lấy tham chiếu đến phương thức, không thực thi phương thức. Python không báo lỗi vì biểu thức đó hợp lệ: lấy một phương thức mà không gọi vẫn là thao tác hợp lệ. Phải viết `self._cache.clear()` để xóa các phần tử.

## 6. Số lần gọi dịch vụ và thời gian tiết kiệm

Theo kịch bản sau khi sửa:
- Bike 5.2: gọi lần 1.
- Car 5.2: gọi lần 2.
- Bike 5.8: gọi lần 3.
- Bike 5.24: dùng lại khóa `(5.2, "Bike")`.
- 1.000 lần hỏi lại Car 5.2: đều dùng cache.
- Sau đổi surge và `reset()`, hỏi Car 5.2: gọi lần 4.

Tổng cộng **4 lần gọi dịch vụ**. Nếu không có cache, bốn yêu cầu ban đầu + 1.000 lần hỏi lại + một lần sau reset = **1.005 lần**. Cache tránh được 1.001 lần gọi. Với 300 ms mỗi lần, thời gian dịch vụ tiết kiệm 1.001 × 300 = **300.300 ms = 300,3 giây** (chưa tính chi phí tra cứu dict).

## 7. Kích thước cache

Nếu quãng đường hợp lệ từ 0,1 đến 50 km theo bước 0,1 km thì có 500 mức quãng đường. Với 2 loại xe, tối đa có **500 × 2 = 1.000 khóa** cho một trạng thái surge.

Cache không tự giới hạn nếu đầu vào không giới hạn; nếu nhận quãng đường tùy ý, số khóa có thể tăng mãi. Trong bài toán này miền quãng đường giới hạn nên số khóa tối đa nhỏ. Cache không đáng dùng khi dữ liệu ít lặp lại, chi phí tính giá rất rẻ, dữ liệu thay đổi liên tục hoặc chi phí quản lý cache lớn hơn lợi ích. Khi surge đổi phải reset để tránh giá cũ.

## 8. Bộ dữ liệu thử

| Trường hợp | Đầu vào / thao tác | Kết quả mong đợi | Kết quả chạy sau sửa |
|---|---|---|---|
| Hai loại xe cùng quãng đường | Bike 5.2, Car 5.2 | 35400 và 90700; 2 lần gọi | Đạt |
| Hai quãng đường cùng mức làm tròn | Bike 5.2 rồi Bike 5.24 | Cùng giá 35400; lần hai dùng cache | Đạt |
| Khác mức làm tròn | Bike 5.8 | 37900; khóa khác 5.2 | Đạt |
| Hỏi lại sau reset | Car 5.2, surge đổi 1.5, reset, hỏi lại | 136100; cache có 1 giá mới | Đạt |
| Surge đổi nhưng không reset | Lưu Car 5.2 ở surge 1.0, đổi 1.5 rồi hỏi lại | Vẫn trả giá cũ 90700; cho thấy bắt buộc reset | Đạt theo đặc tính cache |
| 1.000 lần hỏi cùng khóa | Hỏi Car 5.2 lặp 1.000 lần | Chỉ một lần gọi dịch vụ cho khóa đó | Đạt |

Lệnh kiểm tra: `python bao_gia.py` và `pytest -q` trong thư mục `bt1`.
