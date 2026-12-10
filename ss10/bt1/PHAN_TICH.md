# PHÂN TÍCH BT1 – SlipStack

## 1. Chuỗi nút và nguyên nhân lỗi

Sau ba lần `push` theo thứ tự PX01, PX02, PX03, vì `push` chèn ở đầu nên chuỗi là:

```text
head
 |
 v
[PX03] -> [PX02] -> [PX01] -> None
```

Trong mã cũ, `pop()` chỉ đọc `self.head.value` rồi trả về, không thay đổi `head`. Vì vậy sau lần `pop` đầu tiên, `head` vẫn trỏ tới nút PX03. Lần `pop` tiếp theo tiếp tục đọc PX03; `_size` cũng không giảm. Nút PX02 và PX01 không được lấy ra.

## 2. Sửa pop và thứ tự thao tác

Cách sửa:

```python
value = self.head.value
self.head = self.head.next
self._size -= 1
return value
```

Phải đọc giá trị trước khi chuyển `head`, vì sau khi chuyển, nút cũ không còn được truy cập qua `self.head`. Nếu chuyển `head` trước rồi mới đọc `self.head.value`, ta sẽ lấy giá trị của nút kế tiếp, làm mất phiếu trên cùng; nếu đang ở nút cuối, có thể truy cập `None.value` và phát sinh lỗi.

Sau khi gán `self.head = self.head.next`, nút PX03 cũ không còn được chuỗi ngăn xếp tham chiếu tới (miễn là không có tham chiếu nào khác). Python sẽ tự thu hồi đối tượng khi nó không còn được tham chiếu, thông qua cơ chế quản lý bộ nhớ/garbage collection.

## 3. Sửa peek

`peek()` trên ngăn xếp rỗng phải ném `IndexError("ngăn xếp rỗng")`, không trả `None`. `None` có thể bị hiểu là một mã phiếu hợp lệ hoặc khiến giao diện hiển thị “phiếu: None” thay vì báo ngăn xếp đã hết. Điều này làm nhân viên hiểu sai trạng thái quầy. Vì vậy cần kiểm tra rỗng và ném đúng ngoại lệ như đặc tả.

## 4. Độ phức tạp và _size

| Thao tác | Big-O | Lý do |
|---|---|---|
| `push` | O(1) | Tạo một nút, nối vào đầu |
| `pop` | O(1) | Đọc đầu, chuyển `head` sang nút kế |
| `peek` | O(1) | Đọc trực tiếp `head.value` |
| `size` | O(1) | Trả về `_size` |

Cần `_size` để lấy số lượng phiếu trong O(1). Nếu không lưu `_size`, phải duyệt toàn bộ chuỗi để đếm, mất O(n).

## 5. Bốn bộ dữ liệu thử

1. **Chồng một phiếu:** push PX01; peek trả PX01; pop trả PX01; sau đó `is_empty()` là True và `size()` là 0.
2. **Pop trên chồng rỗng:** gọi pop khi mới khởi tạo; nhận `IndexError("ngăn xếp rỗng")`.
3. **Push sau khi pop hết:** push PX01, pop PX01, push PX02; peek và pop đều trả PX02; cuối cùng size bằng 0.
4. **Peek hai lần liên tiếp:** push PX01 rồi PX02; hai lần peek đều trả PX02, size vẫn bằng 2 vì peek không lấy phần tử.

## 6. So sánh LinkedStack và ArrayStack

| Tiêu chí | SlipStack (chuỗi nút) | ArrayStack (Python list, đỉnh ở cuối) |
|---|---|---|
| `push` | O(1) | O(1) trung bình, đôi khi cần cấp phát lại |
| `pop` | O(1) | O(1) |
| `peek` | O(1) | O(1) |
| `size` | O(1) nếu lưu số lượng | O(1) với `len(list)` |
| Bộ nhớ thêm | Mỗi nút cần thêm tham chiếu `next`; cấp phát từng nút | Không cần nút/`next`; list có thể có dung lượng dự phòng |

SlipStack phù hợp khi muốn cài đặt bằng liên kết nút và không dùng list để lưu phiếu. ArrayStack thường gọn hơn về cấu trúc nút, nhưng list có thể giữ dung lượng dự phòng khi tăng/giảm.
