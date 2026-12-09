# PHAN TICH - CellphoneS Pre-order CLI

## 1. Input và output

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem toàn bộ | Chọn `1` ở menu phụ | In chuỗi từ `to_text(head)` và tổng số khách. |
| Xem một trang | Chọn `2`, nhập vị trí bắt đầu | In tối đa 3 khách, kèm vị trí thật trong danh sách. Trang cuối có thể chỉ còn 1 hoặc 2 khách. |
| Khách đặt cọc | Mã khách dạng `KH` + 3 chữ số | Nếu hợp lệ và chưa tồn tại thì thêm cuối, báo vị trí mới. |
| Chèn ưu tiên | Mã khách, vị trí từ 1 đến n+1 | Chèn tại vị trí yêu cầu; cập nhật `head` hoặc `tail` nếu chèn ở đầu/cuối. |
| Hủy suất | Vị trí từ 1 đến n | Xóa node tại vị trí đó, báo mã khách đã hủy; cập nhật đầu/cuối khi cần. |
| Thoát | Chọn `5` | In thông báo thoát và kết thúc. |

## 2. Trường hợp lỗi và bẫy dữ liệu

- Mã khách không đúng dạng `KH` theo sau bởi đúng 3 chữ số: báo `Mã khách không hợp lệ.`
- Mã khách đã có: báo `Mã khách đã tồn tại.` Việc kiểm tra trùng được thực hiện trước khi hỏi vị trí chèn.
- Vị trí không phải số nguyên, bằng 0 hoặc ngoài giới hạn: báo `Vị trí không hợp lệ. Vui lòng nhập từ 1 đến ...`; giới hạn được tính theo số node hiện tại.
- Menu chính hoặc menu phụ không đúng lựa chọn: báo `Lựa chọn không hợp lệ.`
- Hủy khi danh sách rỗng: báo `Danh sách đặt cọc đang trống.`
- Trang bắt đầu ở vị trí n-1: chỉ in hai khách cuối. Vị trí bắt đầu lớn hơn n bị từ chối.

## 3. Luồng chương trình

1. Tạo danh sách mẫu và khởi tạo `PreorderList`, tính `tail` từ `head`.
2. Lặp menu chính cho đến khi người dùng chọn thoát.
3. Mỗi nhánh menu chỉ nhận dữ liệu và gọi phương thức nghiệp vụ; các phương thức trong `dat_coc.py` không nhập hoặc in.
4. Trước khi chèn, chuẩn hóa mã về chữ hoa, kiểm tra định dạng rồi kiểm tra trùng.
5. Trước khi xóa hoặc xem trang, kiểm tra vị trí theo số node hiện tại.
6. Sau mỗi thao tác, tiếp tục quay lại menu; dữ liệu nhập sai không làm chương trình dừng.

## 4. Sơ đồ con trỏ

Ký hiệu `A -> B` là `A.next = B`.

### Chèn vào vị trí 1

Trước: `head -> A -> B -> C`, `tail = C`

Tạo `X`, gán `X.next = head`, rồi `head = X`.

Sau: `head -> X -> A -> B -> C`, `tail = C`.

Node thay đổi `next`: node mới `X`. `head` thay đổi; `tail` giữ nguyên. Nếu danh sách rỗng, `head = tail = X`.

### Chèn vào giữa (ví dụ giữa A và B)

Trước: `head -> A -> B -> C`

Gán `X.next = A.next`, sau đó `A.next = X`.

Sau: `head -> A -> X -> B -> C`.

Hai liên kết liên quan là `X.next` và `A.next`; `head`, `tail` không đổi.

### Chèn vào vị trí n+1

Trước: `head -> A -> B`, `tail = B`

Gán `B.next = X`, rồi `tail = X`; `X.next` mặc định là `None`.

Sau: `head -> A -> B -> X`, `tail = X`.

### Hủy vị trí n

Trước: `head -> A -> B -> C`, `tail = C`

Tìm node trước cuối là `B`, gán `B.next = C.next` (tức `None`), rồi `tail = B`.

Sau: `head -> A -> B`, `tail = B`.

## 5. Số node phải đi qua và Big-O

Với vị trí k tính từ 1:

- `get(k)`: đi qua k node trong trường hợp thông thường, O(k), tổng quát O(n).
- `insert_at(k)`: chèn đầu O(1); vị trí k lớn hơn 1 cần đi đến node k-1, tối đa k-1 node, O(k), tổng quát O(n).
- `remove_at(k)`: xóa đầu O(1); trường hợp khác cần đi đến node k-1, tối đa k-1 node, O(k), tổng quát O(n).
- `page(start)`: đi qua `start-1` node để đến đầu trang, sau đó tối đa 3 node để lấy dữ liệu; O(start+3), tổng quát O(n).

So với list Python, chèn đầu của linked list chỉ đổi `head` và một liên kết nên O(1). Với Python list, các phần tử hiện có phải dịch sang phải để tạo chỗ nên O(n). Đổi lại, linked list cần duyệt để tìm vị trí; Python list truy cập theo chỉ số O(1).
