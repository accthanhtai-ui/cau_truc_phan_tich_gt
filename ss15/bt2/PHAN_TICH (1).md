# PHAN_TICH – BT2: Sổ tài xế

## 1. Input / Output

| Hàm / phương thức | Đầu vào | Trả về khi bình thường | Trường hợp biên / bị từ chối |
|---|---|---|---|
| `normalize` (có sẵn) | `code: str` | Chuỗi bỏ khoảng trắng hai đầu và viết hoa | Bài giả định mã nhập là chuỗi |
| `is_valid_code` | `code: str` đã chuẩn hóa | `True` nếu có tiền tố `TX` và theo sau đúng 4 hoặc 5 chữ số | `False` với chuỗi rỗng, sai tiền tố, ký tự không phải số hoặc độ dài sai |
| `register` | `code: str`, `name: str` | Chuỗi `Đã đăng ký TX....: tên`; trạng thái ban đầu là `Nghỉ` | Sai dạng: `Mã không hợp lệ: ...`; trùng sau chuẩn hóa: `Mã đã tồn tại: ...`; không thay tên cũ |
| `set_status` | `code: str`, `status: str` | Chuỗi `TX....: trạng thái`; cập nhật bộ đếm nếu trạng thái thực sự đổi | Trạng thái sai được báo trước khi tra mã; mã hợp lệ nhưng không có trong sổ: `Không có tài xế ...` |
| `lookup` | `code: str` | Chuỗi `mã | tên | trạng thái` | Không tìm thấy: `Không có tài xế ...` |
| `count_available` | Không có | Số nguyên tài xế đang `Sẵn sàng` | Không duyệt bảng; luôn đọc thuộc tính bộ đếm |

Mọi mã đầu vào đều được `normalize()` trước khi kiểm tra hoặc tra cứu, vì thế `" tx1002 "`, `"Tx1002"` và `"TX1002"` cùng chỉ một khóa `"TX1002"`.

## 2. Chạy tay sáu lệnh `set_status`

Trước các lệnh này, TX1001 và TX1002 đều được đăng ký với trạng thái `Nghỉ`; bộ đếm ban đầu bằng 0.

| Lệnh | Trạng thái TX1001 | Trạng thái TX1002 | Bộ đếm sẵn sàng |
|---|---|---|---:|
| `set_status("TX1001", "Sẵn sàng")` | Sẵn sàng | Nghỉ | 1 |
| `set_status("tx1002", "Sẵn sàng")` | Sẵn sàng | Sẵn sàng | 2 |
| `set_status("TX1002", "Đang chở khách")` | Sẵn sàng | Đang chở khách | 1 |
| `set_status("TX1001", "Sẵn sàng")` | Sẵn sàng | Đang chở khách | 1 |
| `set_status("TX9999", "Nghỉ")` | Sẵn sàng | Đang chở khách | 1 |
| `set_status("TX1001", "Bay")` | Sẵn sàng | Đang chở khách | 1 |

Lệnh thứ tư không tăng bộ đếm vì tài xế vốn đã `Sẵn sàng`. Lệnh thứ năm không tìm thấy tài xế nên không đổi dữ liệu. Lệnh thứ sáu bị từ chối do trạng thái sai trước khi tra cứu mã.

## 3. Giá trị lưu trong HashTable

Mỗi khóa là mã đã chuẩn hóa. Giá trị là một list gồm `[tên, trạng thái]`, ví dụ sau khi đăng ký hai tài xế:

```text
HashTable
  bucket ...:
    ["TX1001", ["Nguyễn Văn An", "Nghỉ"]]
    ["TX1002", ["Trần Thị Bình", "Nghỉ"]]
```

Tên và trạng thái được đặt trong list để `set_status()` có thể cập nhật `driver[1]` trực tiếp. List này chính là đối tượng đang được HashTable giữ; không cần gọi `put()` lại. Sổ tài xế chỉ dùng HashTable đã cho, không dùng dict hoặc set Python để lưu dữ liệu.

## 4. Vì sao `count_available()` không được duyệt bảng?

Màn hình gọi hàm mỗi giây, vì vậy số tài xế sẵn sàng được duy trì trong `_available_count`. Khi trạng thái đổi:
- Từ trạng thái khác sang `Sẵn sàng`: tăng 1.
- Từ `Sẵn sàng` sang trạng thái khác: giảm 1.
- Đặt lại cùng trạng thái: không thay đổi.
- Lệnh bị từ chối: không thay đổi.

`count_available()` chỉ `return self._available_count`, nên O(1). Nếu mỗi lần gọi phải duyệt 100.000 tài xế thì 100.000 lần gọi cần tối đa 100.000 × 100.000 = **10.000.000.000 lượt kiểm tra trạng thái** (10 tỷ), chưa tính chi phí vòng lặp.

## 5. Kiểm tra mã tồn tại và chuẩn hóa

`register()` chuẩn hóa mã trước, kiểm tra định dạng rồi gọi `self._table.get(code)`. HashTable tính vị trí từ mã và tìm trong bucket; với phân bố băm tốt, tra cứu và kiểm tra trùng có chi phí trung bình O(1), trường hợp xấu nhất O(n) nếu nhiều khóa va chạm. Không cần duyệt toàn bộ sổ.

Chuẩn hóa trước khi kiểm tra giúp các cách viết khác nhau của cùng mã không tạo ra bản ghi trùng. Nếu kiểm tra trước khi chuẩn hóa, `"TX1001"` và `" tx1001 "` có thể bị xem là hai chuỗi khác nhau.

## 6. Bộ dữ liệu thử

| Đầu vào / thao tác | Kết quả mong đợi (tính trước) | Kết quả chạy thật |
|---|---|---|
| Đăng ký `" tx1002 "` rồi tra `"Tx1002"` | Đăng ký TX1002; tra ra cùng bản ghi, trạng thái Nghỉ | Đạt |
| Đăng ký TX1001 hai lần, lần hai nhập `tx1001` | Lần hai báo `Mã đã tồn tại: TX1001`; tên cũ giữ nguyên | Đạt |
| Đăng ký `TX12A4`, `TX123`, `TX123456`, `AB1234` | Tất cả báo mã không hợp lệ | Đạt |
| Đặt `TX1001` Sẵn sàng hai lần | Bộ đếm vẫn là 1, không thành 2 | Đạt |
| Gọi `set_status("TX9999", "Bay")` | Báo trạng thái không hợp lệ trước khi báo không có tài xế | Đạt |
| 100.000 tài xế, một nửa sẵn sàng, gọi đếm 100.000 lần | Bộ đếm 50.000; tổng các kết quả đếm là 5.000.000.000; hoàn thành trong giới hạn test | Đạt |

## 7. Độ phức tạp

Gọi `n` là số tài xế, `k` là độ dài mã (tối đa 7 ký tự), `b` là số phần tử trong bucket được tra.

| Hàm / phương thức | Thời gian trung bình | Trường hợp xấu | Bộ nhớ phụ | Lý do |
|---|---:|---:|---:|---|
| `normalize` | O(k) | O(k) | O(k) cho chuỗi mới | Duyệt/biến đổi mã |
| `is_valid_code` | O(k), với k tối đa 7 xem như O(1) | O(k) | O(1) | Kiểm tra độ dài, tiền tố và chữ số |
| `register` | O(1) trung bình, khấu hao khi resize | O(n) khi va chạm | O(1) cho bản ghi mới; resize tạm O(n) | Kiểm tra định dạng, get và put HashTable |
| `set_status` | O(1) trung bình | O(n) khi va chạm | O(1) | Tra bucket rồi cập nhật list và bộ đếm |
| `lookup` | O(1) trung bình | O(n) khi va chạm | O(1) | Một lần get, tạo chuỗi kết quả |
| `count_available` | O(1) | O(1) | O(1) | Chỉ đọc một số nguyên |
| `HashTable.put/get` | O(1) trung bình | O(n) | put có thể cần O(n) khi resize | Bảng băm chaining, tự tăng gấp đôi khi tải vượt 0,75 |

Bộ nhớ lưu sổ là O(n). Bảng băm có số bucket tỷ lệ với số bản ghi sau các lần mở rộng. Bộ đếm chỉ tốn O(1) bộ nhớ phụ.

## 8. Lệnh kiểm tra

Chạy trong thư mục `bt2`:

```bash
python so_tai_xe.py
pytest -q
```

Bài dùng đúng HashTable có sẵn, giữ nguyên tên lớp/phương thức/tham số và các thông báo theo đề.
