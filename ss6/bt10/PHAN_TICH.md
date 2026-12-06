# PHÂN TÍCH BÀI 10 – HÀNG ĐỢI VÒNG

## 1. Phân tích Input / Output

| Phương thức | Đầu vào | Giá trị trả về |
|---|---|---|
| `KitchenQueue(capacity)` | `capacity`: số nguyên dương | Tạo hàng rỗng; giá trị không hợp lệ báo `ValueError("Sức chứa phải là số nguyên dương")` |
| `enqueue(code)` | `code`: mã đơn (thường là chuỗi) | `True` nếu thêm được; `False` nếu hàng đầy, dữ liệu giữ nguyên |
| `dequeue()` | Không có | Mã đơn đầu hàng và xóa nó; `None` nếu rỗng |
| `peek()` | Không có | Mã đơn đầu hàng; `None` nếu rỗng |
| `size()` | Không có | Số đơn đang chờ, số nguyên |
| `is_full()` | Không có | `True` nếu đủ capacity, ngược lại `False` |
| `to_list()` | Không có | Danh sách mã đơn theo thứ tự FIFO, không làm thay đổi hàng |

## 2. Thiết kế hàng đợi vòng

Dùng ba thông tin:
- `_data`: vùng cố định đúng `capacity` ô.
- `_front`: chỉ số ô đang chứa đơn đầu hàng.
- `_size`: số đơn hiện có.

Ô ghi đơn mới:
`rear = (_front + _size) % _capacity`.

Ô đầu hàng sau khi lấy:
`_front = (_front + 1) % _capacity`.

Phép modulo `% _capacity` làm chỉ số quay về 0 sau khi vượt ô cuối. Không cần dịch các phần tử.

## 3. Mô phỏng bẫy 2 – hàng 3 chỗ

Ô trống được ký hiệu `·`. Hàng ban đầu đầy:

| Bước | Ô 0 | Ô 1 | Ô 2 | `_front` | `_size` |
|---|---|---|---|---:|---:|
| Thêm A, B, C | A | B | C | 0 | 3 |
| Lấy A | · | B | C | 1 | 2 |
| Lấy B | · | · | C | 2 | 1 |
| Thêm D | D | · | C | 2 | 2 |
| Thêm E | D | E | C | 2 | 3 |

Thứ tự logic cuối cùng đọc từ `_front = 2`: `C, D, E`. Mặc dù vị trí vật lý không liên tiếp, thứ tự FIFO vẫn đúng.

## 4. So sánh với `pop(0)`

Với list có 50 chỗ và liên tục duy trì hàng đầy 50 đơn, mỗi `pop(0)` phải dịch 49 tham chiếu. Khi xử lý 200.000 đơn theo kiểu nạp đủ 50 rồi lấy từng đơn, tổng số lượt dịch là:
`4.000 × (49 + 48 + ... + 1 + 0) = 4.900.000`.

Hàng đợi vòng thực hiện 200.000 lần thêm và 199.960 lần lấy trong kịch bản giữ lại 40 đơn mới nhất, với 0 tham chiếu phải dịch. Mỗi thao tác chỉ cập nhật một vài biến số nguyên và một ô mảng.
## 5. Nếu muốn tự mở rộng trong tương lai

Khi mở rộng, tạo mảng mới rồi chép theo thứ tự logic, không chép nguyên thứ tự vật lý:
`new_data[i] = old_data[(_front + i) % old_capacity]` với `i` từ `0` đến `_size - 1`.
Sau đó đặt `_front = 0`, cập nhật capacity mới. Như vậy đơn đầu hàng luôn nằm ở ô 0 của vùng mới và thứ tự FIFO được giữ nguyên.

## 6. Bộ dữ liệu thử và kết quả

| # | Đầu vào / thao tác | Kết quả mong đợi | Kết quả chạy |
|---:|---|---|---|
| 1 | `KitchenQueue(0)` | `ValueError` đúng thông báo | Đạt |
| 2 | Capacity 2; enqueue A, B, C | `True, True, False`; hàng `[A, B]` | Đạt |
| 3 | Hàng rỗng; dequeue, peek | `None, None` | Đạt |
| 4 | Capacity 3; thêm A,B,C; lấy A,B; thêm D,E | `[C,D,E]`, đầy | Đạt |
| 5 | Capacity 1; thêm A, lấy A, thêm B, lấy B | `True, A, True, B`; `_data == [None]` | Đạt |
| 6 | Capacity 50; thêm 200.000 mã, lấy 199.960 | Còn 40; đầu hàng `GF199960` | Đạt |

## 7. Độ phức tạp

| Thao tác | Thời gian |
|---|---|
| `enqueue` | `O(1)` |
| `dequeue` | `O(1)` |
| `peek` | `O(1)` |
| `size` | `O(1)` |
| `is_full` | `O(1)` |
| `to_list` | `O(n)` vì phải tạo danh sách kết quả |

Bộ nhớ vùng lưu trữ là `O(capacity)`. Bộ nhớ phụ của các thuộc tính chỉ số là `O(1)`; riêng `to_list()` cần `O(n)` bộ nhớ để trả về bản sao theo thứ tự logic.

## 8. Kết luận

Hàng đợi vòng giữ vùng nhớ cố định, chỉ cập nhật chỉ số đầu và cuối logic bằng phép modulo. Mỗi lần thêm/lấy không dồn phần tử, giữ đúng FIFO, từ chối khi đầy và xóa ô vừa lấy về `None`.
