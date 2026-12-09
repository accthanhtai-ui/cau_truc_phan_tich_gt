# PHAN TICH - Galaxy Play Watch History CLI

## 1. Input và output

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem lịch sử | Chọn thứ tự 1 hoặc 2 | `1`: mới nhất trước bằng `to_text_backward`; `2`: cũ nhất trước bằng `to_text`; sau đó in số mục. |
| Xem một phim | Tên phim | Tên hợp lệ được thêm vào cuối. Nếu vượt 6 mục, xóa mục cũ nhất. |
| Xóa mục vừa xem | Không cần input | Xóa node ở `tail`, tức phim mới nhất; nếu rỗng thì báo lỗi theo yêu cầu. |
| Nhập mục cũ | Tên phim | Thêm vào đầu nếu còn dưới 6 mục; nếu đã đủ 6 thì từ chối. |
| Thoát | Chọn `5` | Kết thúc chương trình. |

## 2. Trường hợp lỗi và bẫy dữ liệu

- Tên phim rỗng hoặc dài hơn 40 ký tự: báo `Tên phim không hợp lệ.`
- Chọn menu chính hoặc menu phụ ngoài lựa chọn: báo `Lựa chọn không hợp lệ.`
- Xóa khi danh sách rỗng: phương thức ném `IndexError("danh sách rỗng, không có phần tử để xóa")`; menu bắt lỗi và in `Lỗi: Lịch sử xem đang trống`.
- Khi thêm phim thứ bảy, `add_watched` tự xóa node cũ nhất để giữ `size = 6`.
- Khi nhập mục cũ mà đã đủ 6 mục, không thay đổi danh sách và báo `Lịch sử đã đủ 6 mục, không thể nhập thêm.`
- Node duy nhất bị xóa ở đầu nào cũng phải đưa cả `head`, `tail` về `None`, `size` về 0.

## 3. Luồng chương trình

1. Tạo lịch sử mẫu gồm bốn phim theo thứ tự cũ nhất đến mới nhất.
2. Lặp menu chính.
3. Xem lịch sử theo chiều người dùng chọn; in số mục sau chuỗi.
4. Khi xem phim, kiểm tra tên rồi thêm cuối; nếu vượt giới hạn thì xóa đầu.
5. Khi xóa mục vừa xem, gọi `remove_last`; bắt `IndexError` để chương trình không dừng.
6. Khi nhập mục cũ, kiểm tra tên và giới hạn rồi thêm đầu.
7. Dữ liệu sai chỉ tạo thông báo, sau đó chương trình quay lại menu.

## 4. Sơ đồ liên kết

Ký hiệu `A <-> B` nghĩa là `A.next = B` và `B.prev = A`.

### remove_first với 3 node

Trước:

`head -> A <-> B <-> C <- tail`

- Node A bị xóa.
- Gán `head = A.next` (B), sau đó `B.prev = None`.
- `tail` vẫn là C; `size` giảm 1.

Sau:

`head -> B <-> C <- tail`

### remove_first với 1 node

Trước: `head = tail = A`, `A.prev = A.next = None`.

Gán `head = A.next` là `None`. Vì head rỗng, gán `tail = None`; giảm size.

Sau: `head = tail = None`, `size = 0`.

### remove_last với 3 node

Trước:

`head -> A <-> B <-> C <- tail`

- Node C bị xóa.
- Gán `tail = C.prev` (B), sau đó `B.next = None`.
- `head` vẫn là A; `size` giảm 1.

Sau:

`head -> A <-> B <- tail`

### remove_last với 1 node

Trước: `head = tail = A`, `A.prev = A.next = None`.

Gán `tail = A.prev` là `None`. Vì tail rỗng, gán `head = None`; giảm size.

Sau: `head = tail = None`, `size = 0`.

## 5. So sánh danh sách đơn và danh sách đôi

| Thao tác | Danh sách liên kết đơn | Danh sách liên kết đôi |
|---|---|---|
| Thêm đầu | O(1) | O(1) |
| Thêm cuối | O(1) nếu có tail; nếu không có tail là O(n) | O(1) |
| Xóa đầu | O(1) | O(1) |
| Xóa cuối | O(n), phải tìm node đứng trước tail | O(1), dùng `tail.prev` |
| In mới nhất trước | O(n) thời gian và cần cấu trúc phụ/đảo liên kết để đảo thứ tự | O(n), đi trực tiếp từ tail qua prev |

Mỗi node của danh sách đơn lưu một liên kết `next`. Mỗi node của danh sách đôi lưu thêm `prev`, vì vậy tốn thêm một con trỏ cho mỗi node. Đổi lại, danh sách đôi xóa cuối và duyệt ngược thuận tiện, không cần tìm node đứng trước tail hoặc đảo danh sách.
