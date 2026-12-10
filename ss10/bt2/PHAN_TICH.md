# PHÂN TÍCH BT2 – PackingQueue

## 1. Chuỗi nút sau ba lần enqueue

Mỗi lần thêm đơn, đơn mới phải nối sau `tail`. Tuy nhiên mã cũ chỉ gán `self.tail.next = node` mà không cập nhật `self.tail = node`.

Diễn biến:
- Sau TK101: `head` và `tail` cùng trỏ TK101.
- Thêm TK102: `TK101.next` trỏ TK102, nhưng `tail` vẫn trỏ TK101.
- Thêm TK103: do `tail` vẫn là TK101, lệnh gán `tail.next = node` ghi đè liên kết TK102 bằng TK103.

Chuỗi cuối cùng của mã cũ:

```text
head, tail
    |
    v
 [TK101] -> [TK103] -> None

 [TK102] -> None   (không còn được nối từ hàng đợi)
```

TK102 bị mất khỏi chuỗi vì liên kết từ TK101 tới TK102 bị ghi đè khi thêm TK103. `_size` vẫn tăng nên số lượng đếm không khớp số nút có thể đi qua.

## 2. Sửa enqueue và peek

Ở nhánh hàng không rỗng, cần thực hiện cả hai lệnh theo thứ tự:

```python
self.tail.next = node
self.tail = node
```

Lệnh đầu nối nút mới vào cuối hàng hiện tại; lệnh sau cập nhật `tail` để luôn trỏ nút cuối mới nhất. Khi hàng rỗng, nút mới vừa là `head` vừa là `tail`.

Sau khi sửa enqueue, `peek()` vẫn sai nếu trả `self.tail.value`, vì tail là đơn vào sau cùng, không phải đơn sẽ được xử lý tiếp theo. `peek()` phải trả `self.head.value`.

## 3. Hàng rỗng rồi thêm lại

Sau khi dequeue TK101, rồi TK102, rồi TK103:
- Sau TK101: `head` trỏ TK102, `tail` trỏ TK103.
- Sau TK102: `head` trỏ TK103, `tail` trỏ TK103.
- Sau TK103: `head` trở thành `None`; `tail` cũng phải được gán về `None`.

Khi enqueue TK104 vào hàng rỗng, nhánh `tail is None` chạy và gán cả `head` lẫn `tail` trỏ tới nút TK104. TK105 sau đó được nối sau TK104 và trở thành tail.

Cần sửa dequeue bằng cách kiểm tra sau khi chuyển head:

```python
self.head = self.head.next
if self.head is None:
    self.tail = None
```

Nếu không đặt tail về None, lần enqueue tiếp theo sẽ xem hàng vẫn không rỗng và nối nút mới vào tail cũ, trong khi head đang None. Hàng sẽ không thể lấy đơn mới ra đúng cách.

## 4. Vì sao enqueue dựa vào tail is None?

Trong hàng đợi hợp lệ, hàng rỗng thì cả `head` và `tail` đều là `None`; hàng có phần tử thì cả hai đều trỏ tới nút hợp lệ. Do đó `tail is None` là dấu hiệu để nhận biết cần khởi tạo cả head và tail cho nút đầu tiên.

## 5. Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| `enqueue` | O(1) | Nối trực tiếp sau tail và cập nhật tail |
| `dequeue` | O(1) | Lấy head và chuyển sang nút kế |
| `peek` | O(1) | Đọc trực tiếp head |
| `size` | O(1) | Trả về `_size` |

Nếu không có `tail`, muốn enqueue vào cuối chuỗi phải duyệt từ head tới nút cuối, nên tốn O(n).

## 6. Bốn bộ dữ liệu thử

1. **Hàng một đơn:** enqueue TK101; peek và dequeue trả TK101; size bằng 0, head và tail đều None.
2. **Lấy hết rồi thêm lại:** enqueue TK101, dequeue TK101, enqueue TK102; peek/dequeue tiếp theo trả TK102.
3. **Peek khi rỗng:** gọi peek trên hàng mới tạo; nhận `IndexError("hàng đợi rỗng")`.
4. **Thêm xen kẽ lấy:** enqueue TK101, TK102; dequeue trả TK101; enqueue TK103; hai lần dequeue tiếp theo lần lượt trả TK102 và TK103.

## 7. Vì sao test kiểm tra tail is None?

Kết quả dequeue cuối cùng có thể vẫn đúng vì giá trị ở head được trả về chính xác. Nhưng nếu tail không được đặt về None, cấu trúc dữ liệu đã ở trạng thái không hợp lệ: head là None nhưng tail vẫn trỏ nút cũ. Test kiểm tra `q.tail is None` để phát hiện lỗi tiềm ẩn này, đặc biệt vì enqueue tiếp theo sẽ dựa vào tail để quyết định hàng đang rỗng hay không.
