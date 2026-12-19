
# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tạo đơn | Số điện thoại (str), danh sách thuốc (str) | Tạo mã đơn mới DTxxxx | Số điện thoại sai: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` |
| 1. Tạo đơn | Thuốc dạng `PARA x2, VITC x1` | Lưu danh sách thuốc vào đơn | Sai định dạng: `Dòng thuốc sai dạng: <phần sai>` |
| 1. Tạo đơn | Thuốc viết hoa/thường khác nhau | Lưu mã thuốc đã chuẩn hóa thành chữ hoa | Thuốc trùng: `Thuốc lặp trong đơn: <MÃ>` |
| 2.1. Danh sách đơn | Số điện thoại (str) | In các mã đơn theo thứ tự tạo | `Khách <số> chưa có đơn` |
| 2.2. Thuốc mua nhiều nhất | Số điện thoại (str) | In mã thuốc và tổng số lượng mua | `Khách <số> chưa có đơn` |
| 3. Hủy đơn | Mã đơn (str) | Hủy đơn và cập nhật hai dict | `Không có đơn <MÃ>` |
| 4. Thoát | Lựa chọn 4 | Kết thúc chương trình | Không có |

### Các trường hợp kiểm tra dữ liệu

- Số điện thoại phải có đúng 10 chữ số và bắt đầu bằng số 0.
- Khoảng trắng đầu và cuối số điện thoại được loại bỏ.
- Mã thuốc phải có từ 2 đến 8 chữ cái hoặc chữ số.
- Mã thuốc không phân biệt chữ hoa và chữ thường.
- Số lượng thuốc phải từ 1 đến 10.
- Mỗi thuốc chỉ được xuất hiện một lần trong một đơn.
- Không chấp nhận dòng thuốc rỗng hoặc thiếu ký tự x.
- Nếu dữ liệu sai thì không tạo đơn và không tăng mã đơn.
- Khi hủy hết đơn của khách, khách bị xóa khỏi dict by_phone.
- Hủy lại đơn đã hủy phải báo không có đơn.

Ví dụ:

| Dữ liệu nhập | Kết quả |
|---|---|
| `PARA x2, VITC x1` | Hợp lệ |
| `PARA x1, para x3` | Thuốc lặp trong đơn: PARA |
| `AMOX 2` | Dòng thuốc sai dạng: AMOX 2 |
| `PARA x0` | Dòng thuốc sai dạng: PARA x0 |
| `PARA x11` | Dòng thuốc sai dạng: PARA x11 |
| `A x2` | Dòng thuốc sai dạng: A |
| `PARA x2, , VITC x1` | Dòng thuốc sai dạng: (phần rỗng) |

## 2. Luồng chương trình

### Bước 1: Khởi tạo

- Gọi hàm make_book().
- Tạo dict orders để lưu thông tin đơn theo mã đơn.
- Tạo dict by_phone để lưu danh sách mã đơn theo số điện thoại.
- Biến next lưu số thứ tự của đơn tiếp theo.

### Bước 2: Hiển thị menu

Chương trình hiển thị 4 chức năng:

1. Tạo đơn.
2. Tra cứu theo khách.
3. Hủy đơn.
4. Thoát.

Người dùng nhập lựa chọn từ bàn phím.

### Bước 3: Xử lý chức năng

**Chức năng 1: Tạo đơn**

1. Nhập số điện thoại.
2. Kiểm tra số điện thoại.
3. Nhập danh sách thuốc.
4. Phân tích từng dòng thuốc bằng hàm parse_items().
5. Sử dụng set để phát hiện thuốc trùng.
6. Nếu tất cả dữ liệu hợp lệ, tạo mã đơn.
7. Lưu đơn vào orders.
8. Dùng setdefault() để thêm mã đơn vào by_phone.
9. Tăng biến next lên 1.

**Chức năng 2: Tra cứu theo khách**

1. Nhập số điện thoại.
2. Kiểm tra số điện thoại.
3. Hiển thị menu phụ.

Nếu chọn 1:
- Gọi orders_of().
- Lấy danh sách mã đơn trực tiếp từ by_phone.
- In danh sách mã đơn theo thứ tự tạo.

Nếu chọn 2:
- Gọi top_medicine().
- Duyệt các đơn của khách.
- Cộng số lượng từng loại thuốc.
- Tìm thuốc có tổng số lượng lớn nhất.
- Nếu bằng nhau, chọn thuốc xuất hiện trước.

**Chức năng 3: Hủy đơn**

1. Nhập mã đơn.
2. Kiểm tra mã đơn có tồn tại không.
3. Lấy số điện thoại của khách.
4. Xóa đơn khỏi orders.
5. Xóa mã đơn khỏi danh sách by_phone.
6. Nếu khách không còn đơn thì xóa khóa số điện thoại.

**Chức năng 4: Thoát**

- In thông báo thoát.
- Kết thúc vòng lặp while.

### Bước 4: Xử lý lỗi

- Sử dụng try/except để bắt lỗi ValueError.
- In thông báo theo đúng yêu cầu.
- Sau khi xảy ra lỗi, chương trình tiếp tục hiển thị menu.
- Không để lỗi dữ liệu làm dừng chương trình.

## 3. Hai dict sau từng thao tác

### Trạng thái ban đầu

orders:

- DT0001: 0912345678, PARA x2, VITC x1
- DT0002: 0987654321, AMOX x1
- DT0003: 0912345678, VITC x3

by_phone:

- 0912345678: [DT0001, DT0003]
- 0987654321: [DT0002]

### Theo các thao tác trong màn hình mẫu

| Thao tác | orders | by_phone |
|---|---|---|
| Khởi tạo sổ mẫu | DT0001, DT0002, DT0003 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002] |
| Tra cứu danh sách đơn của 0912345678 | Không thay đổi | Không thay đổi |
| Tra thuốc mua nhiều nhất của 0912345678 | Không thay đổi | Không thay đổi |
| Tạo đơn có thuốc trùng PARA | Không thay đổi | Không thay đổi |
| Tạo đơn sai dạng AMOX 2 | Không thay đổi | Không thay đổi |
| Tạo đơn hợp lệ cho 0987654321 | Thêm DT0004 | Thêm DT0004 vào danh sách của 0987654321 |
| Hủy DT0001 | Xóa DT0001 | Xóa DT0001 khỏi danh sách 0912345678 |
| Hủy DT0003 | Xóa DT0003 | Xóa khóa 0912345678 vì không còn đơn |

### Ví dụ sau khi tạo đơn hợp lệ

Người dùng nhập:

- Số điện thoại: 0987654321
- Thuốc: PARA x2, VITC x1

orders:

- DT0001: 0912345678, PARA x2, VITC x1
- DT0002: 0987654321, AMOX x1
- DT0003: 0912345678, VITC x3
- DT0004: 0987654321, PARA x2, VITC x1

by_phone:

- 0912345678: [DT0001, DT0003]
- 0987654321: [DT0002, DT0004]

Biến next lúc này bằng 5.

### Ví dụ sau khi hủy hết đơn của khách 0912345678

orders:

- DT0002: 0987654321, AMOX x1

by_phone:

- 0987654321: [DT0002]

Khi tra cứu lại số 0912345678, chương trình thông báo:

`Khách 0912345678 chưa có đơn`

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

### 4.1. Vì sao tạo mã đơn sau khi kiểm tra dữ liệu?

Mã đơn được tạo sau khi kiểm tra thành công số điện thoại và danh sách thuốc.

Lý do:

- Tránh cấp mã cho đơn không hợp lệ.
- Không làm nhảy số thứ tự đơn.
- Đảm bảo mã đơn liên tục.
- Giữ dữ liệu trong hai dict luôn nhất quán.

Ví dụ:

Ban đầu biến next = 4.

Nếu người dùng nhập đơn sai:
- Không tạo mã đơn.
- next vẫn bằng 4.
- Hai dict không thay đổi.

Khi người dùng nhập đơn hợp lệ tiếp theo:
- Đơn được cấp mã DT0004.
- next tăng lên 5.

### 4.2. Phân tích Big-O

Gọi:

- N: Tổng số đơn thuốc của nhà thuốc.
- K: Số đơn của một khách.
- M: Tổng số dòng thuốc trong các đơn của khách đó.

**Cách cũ: Dùng list**

Nếu lưu tất cả đơn trong một list, khi tìm đơn của một khách phải duyệt toàn bộ danh sách.

Độ phức tạp:

O(N)

**Cách mới: Dùng dict**

Sử dụng by_phone để tìm danh sách mã đơn theo số điện thoại.

- Tìm khách trong dict: O(1) trung bình.
- Lấy danh sách đơn của khách: O(1) nếu chỉ lấy tham chiếu danh sách.
- Duyệt các đơn của khách: O(K).

Đối với chức năng tìm thuốc mua nhiều nhất:

- Duyệt K đơn của khách.
- Cộng số lượng thuốc.
- Xử lý M dòng thuốc.

Độ phức tạp: O(K + M).

**Kết luận:**

Dùng dict giúp tra cứu theo khách không cần duyệt toàn bộ N đơn thuốc.

Với 30.000 đơn của 3.000 khách, mỗi lần tra cứu chỉ cần truy cập danh sách đơn của khách tương ứng. Điều này hiệu quả hơn so với cách duyệt toàn bộ danh sách đơn.
