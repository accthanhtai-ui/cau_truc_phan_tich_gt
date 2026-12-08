# PHÂN TÍCH BÀI 2

## 1. Phân tích lỗi

1. Sau `play_first()`, `current` trỏ tới `ZM001`. Sau `next_song()`, `current` trỏ tới `ZM002`. Mã `prev_song()` cũ lại dùng `self.current = self.current.next`, nên đi theo chiều `next` và chuyển tới `ZM003`.

2. Trong `prev_song()`, cần đổi dòng gán thành `self.current = self.current.prev` để lùi về node trước.

3. Ở lần bấm "Bài trước" thứ hai theo mã cũ, `current` đang ở `ZM003`. Node cuối không có node kế tiếp nên `current.next` là `None`. Lệnh gán làm `current = None`; câu lệnh `self.current.value` ở dòng `return` vì vậy gây `AttributeError`.

4. Sau lỗi trên, trình phát không còn giữ con trỏ tới bài đang phát vì `current` đã thành `None`. Phải kiểm tra biên trước khi gán để khi không thể di chuyển, `current` vẫn giữ nguyên node hiện tại.

5. Chỉ dùng `current` để kiểm tra biên:
   - Đang ở bài cuối: `self.current.next is None`.
   - Đang ở bài đầu: `self.current.prev is None`.

6. Với trình phát mới, `current` là `None`. `next_song()` cũ truy cập `self.current.next`, nên báo `AttributeError: 'NoneType' object has no attribute 'next'` ngay tại dòng gán `self.current = self.current.next`.

7. Khi danh sách rỗng, `play_first()` gán `current = head = None`, sau đó truy cập `self.current.value` nên báo `AttributeError`. Cần kiểm tra `head is None` trước; nếu rỗng thì đặt `current = None` và trả về `Danh sách phát đang trống.`

8. Với danh sách liên kết đôi, mỗi lần bấm nút chỉ kiểm tra và đi theo một con trỏ nên tốn `O(1)`, không phụ thuộc số lượng bài. Nếu dùng danh sách liên kết đơn, muốn lùi từ node hiện tại phải duyệt từ `head` để tìm node đứng trước, nên tốn `O(n)` trong trường hợp xấu nhất vì mỗi node chỉ biết node kế tiếp.

## 2. Các phương thức đã sửa

Ba phương thức xử lý riêng trường hợp chưa phát bài nào. `next_song()` kiểm tra `current.next`, còn `prev_song()` kiểm tra `current.prev` trước khi thay đổi `current`. Khi tới biên, phương thức trả thông báo và giữ nguyên bài đang phát.
