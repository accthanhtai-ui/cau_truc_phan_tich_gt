# Phân tích và thiết kế: hàng chờ pha chế

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem hàng chờ | Lựa chọn menu: chuỗi | Danh sách đơn theo giờ đặt tăng dần, nếu cùng giờ thì sắp xếp theo mã đơn | Không có đơn chờ |
| Nhận đơn | Mã đơn (str), giờ đặt (str), tên món (str) | Đã nhận CHxxx | Mã đơn phải có dạng CH và 3 chữ số; Mã đơn đã có; Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00; Tên món không được để trống |
| Pha xong đơn sớm nhất | Lựa chọn menu: chuỗi | Mời nhận mã đơn, tên món và giờ đặt | Không có đơn chờ |
| Đo hai cách xếp | Lựa chọn menu: chuỗi | Bảng thời gian Insertion Sort, Selection Sort và bộ nhớ list chép với n = 1000, 2000, 4000 | Kích thước phải từ 5 trở lên |
| Thoát | Lựa chọn menu: chuỗi | Còn bao nhiêu đơn chờ. Tạm biệt! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ bằng hàm `make_orders()`.
2. Hiển thị menu gồm 5 chức năng.
3. Nhận lựa chọn của người dùng.
4. Xử lý theo lựa chọn:
   - Chọn 1: Gọi `insertion_view()` để tạo danh sách đơn đã sắp xếp và in ra màn hình.
   - Chọn 2: Nhập mã đơn, giờ đặt và tên món. Gọi `add_order()` để kiểm tra dữ liệu và thêm đơn vào cuối hàng chờ.
   - Chọn 3: Gọi `serve()` để tìm và phục vụ đơn sớm nhất, sau đó xóa đơn khỏi hàng chờ.
   - Chọn 4: Gọi `bench()` với các kích thước 1000, 2000 và 4000 để so sánh hai thuật toán sắp xếp.
   - Chọn 5: In số đơn còn lại và kết thúc chương trình.
5. Nếu dữ liệu không hợp lệ, bắt lỗi `ValueError` và in thông báo.
6. Nếu lựa chọn không thuộc từ 1 đến 5, in thông báo lựa chọn không hợp lệ.
7. Lặp lại menu cho đến khi người dùng chọn thoát.

## 3. Số phép so sánh trên hàng gần xếp

Hàng chờ gần xếp là danh sách đã được sắp xếp theo giờ đặt và mã đơn, sau đó chèn thêm 5 đơn có giờ đặt muộn hơn vào đầu danh sách.

- **Insertion Sort:** Khi duyệt các phần tử, thuật toán phát hiện 5 đơn mới nằm sai vị trí và dịch chuyển các đơn cũ sang phải. Số phép so sánh tăng gần tuyến tính theo số lượng phần tử, xấp xỉ O(5n), tức O(n).
- **Selection Sort:** Mỗi lượt phải duyệt phần còn lại để tìm phần tử nhỏ nhất. Số phép so sánh gần như không thay đổi theo mức độ sắp xếp ban đầu.

Công thức số phép so sánh của Selection Sort:

\[
C(n)=\frac{n(n-1)}{2}
\]

Độ phức tạp:

| Thuật toán | Trường hợp hàng gần xếp |
|---|---|
| Insertion Sort | O(n) |
| Selection Sort | O(n²) |

**Nhận xét:** Insertion Sort phù hợp hơn với dữ liệu gần được sắp xếp vì chỉ cần dịch chuyển một số phần tử chưa đúng vị trí. Selection Sort vẫn phải duyệt gần như toàn bộ danh sách ở mỗi lượt.

## 4. Bảng số đo trên máy của bạn

| n | Insertion (ms) | Selection (ms) | bản chép (byte) |
|---|---:|---:|---:|
| 1000 | Điền sau khi chạy | Điền sau khi chạy | Điền sau khi chạy |
| 2000 | Điền sau khi chạy | Điền sau khi chạy | Điền sau khi chạy |
| 4000 | Điền sau khi chạy | Điền sau khi chạy | Điền sau khi chạy |

**Phiên bản Python, máy đo:**

- Python: Điền phiên bản từ lệnh `python --version`.
- Hệ điều hành: Windows.
- Môi trường: Windows PowerShell.
- Máy đo: Điền thông tin máy tính đang sử dụng.

## 5. Bộ nhớ phụ

Hai thuật toán đều tạo một bản sao danh sách ban đầu bằng `list(orders)` để không làm thay đổi hàng chờ gốc.

- **Insertion Sort:** Sắp xếp trực tiếp trên danh sách bản sao, sử dụng một số biến phụ như `i`, `j`, `current`. Bộ nhớ phụ ngoài danh sách sao chép là O(1).
- **Selection Sort:** Sắp xếp trên danh sách bản sao, sử dụng các biến `i`, `j`, `min_index`. Bộ nhớ phụ ngoài danh sách sao chép là O(1).

Danh sách bản sao chiếm bộ nhớ O(n). Vì vậy, tổng bộ nhớ phụ của mỗi hàm là O(n), trong đó phần lớn bộ nhớ được sử dụng để lưu bản sao danh sách.