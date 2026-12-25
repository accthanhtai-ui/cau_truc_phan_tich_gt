# PHÂN TÍCH – BT2: Tra tất cả đơn của khách

## 1. Chạy tay hàm `insert_position` lỗi với `KH03`

Danh sách khóa: `["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"]`.

Mã cũ có nhánh `if keys[mid] == target: return mid`, nên:

| Vòng | lo | hi | mid | keys[mid] | ket_qua | Quyết định |
|---:|---:|---:|---:|---|---:|---|
| 1 | 0 | 6 | 3 | KH03 | 7 (giá trị khởi tạo) | Bằng target nên trả ngay 3 |

Kết quả mã cũ là **3**; đúng phải là **1**, chỉ số đầu tiên có `keys[i] >= "KH03"`.

## 2. Dòng làm thiếu hai đơn và vì sao KH01 vẫn đúng

Dòng lỗi là `if keys[mid] == target: return mid`. Nó trái với đặc tả vị trí chèn: khi `keys[mid] >= target`, phải lưu `ket_qua = mid` rồi tiếp tục tìm bên trái bằng `hi = mid - 1`, không được dừng khi bằng.

Với KH03, hàm trả index 3 nên `orders_of` chỉ thấy GH10088 rồi gặp KH05 và dừng; hai đơn ở index 1, 2 bị bỏ qua. Với KH01 chỉ có một đơn, vị trí tìm thấy duy nhất là index 0 nên trả ngay vẫn cho đúng kết quả.

## 3. Chạy tay `orders_of(orders, "KH07")` của mã lỗi

Sau khi `insert_position` lỗi trả index 5:

| Lượt while | i | keys[i] | Hành động |
|---:|---:|---|---|
| 1 | 5 | KH07 | Thêm GH10160, tăng i lên 6 |
| 2 | 6 | KH07 | Thêm GH10194, tăng i lên 7 |
| 3 | 7 | Không tồn tại | Đọc `keys[7]` gây `IndexError` |

## 4. Vì sao lỗi chỉ xuất hiện với khách ở cuối list? Điều kiện đúng

Khách có đơn ở cuối list khiến vòng lặp tăng `i` đến đúng `len(keys)` sau khi lấy đơn cuối. Mã cũ đọc `keys[i]` trước khi kiểm tra giới hạn, nên phát sinh `IndexError`. Với khách nằm giữa, phần tử kế tiếp có mã khách khác nên điều kiện sai trước khi vượt cuối; khách không có đơn cũng thường dừng ngay tại vị trí chèn.

Điều kiện đúng:

```python
while i < len(keys) and keys[i] == customer:
```

Python đánh giá `and` từ trái sang phải và có short-circuit. Khi `i < len(keys)` sai, vế `keys[i] == customer` không được thực hiện. Nếu đảo thứ tự, Python sẽ đọc `keys[i]` trước và vẫn có thể gây `IndexError`.

## 5. Chạy tay `insert_position` đã sửa với KH03

| Vòng | lo | hi | mid | keys[mid] | ket_qua | Quyết định |
|---:|---:|---:|---:|---|---:|---|
| 1 | 0 | 6 | 3 | KH03 | 7 → 3 | KH03 >= KH03, lưu 3, tìm trái: `hi = 2` |
| 2 | 0 | 2 | 1 | KH03 | 3 → 1 | KH03 >= KH03, lưu 1, tìm trái: `hi = 0` |
| 3 | 0 | 0 | 0 | KH01 | 1 | KH01 < KH03, tìm phải: `lo = 1` |

Vòng lặp kết thúc vì `lo = 1 > hi = 0`; trả **1**, đúng là vị trí đầu tiên của nhóm KH03.

## 6. Độ phức tạp của `orders_of`

Với đúng cách cài đặt trong đề, hàm tạo `keys = [o[0] for o in orders]`, thao tác này tốn `O(n)`. Tìm vị trí chèn tốn `O(log n)`, sau đó lấy k đơn tốn `O(k)`. Tổng thời gian là **O(n + log n + k) = O(n + k) = O(n)**; bộ nhớ phụ là **O(n)** cho list `keys` và tối đa **O(k)** cho kết quả.

Nếu `keys` đã được chuẩn bị sẵn và tái sử dụng, phần tìm kiếm và lấy kết quả chỉ tốn **O(log n + k)**. Duyệt toàn bộ list để lọc khách tốn **O(n)** mỗi lần; lợi ích rõ hơn khi tái sử dụng danh sách khóa đã sắp xếp.

## 7. Đếm số đơn bằng hai lần tìm kiếm nhị phân

Dùng hai biên:
- `left = lower_bound(keys, customer)`: chỉ số đầu tiên có `keys[i] >= customer`.
- `right = upper_bound(keys, customer)`: chỉ số đầu tiên có `keys[i] > customer`.

Số đơn là **`right - left`**. Cả hai lần tìm đều `O(log n)`, nên tổng `O(log n)` nếu đã có `keys`. Có thể cài `upper_bound` bằng điều kiện `keys[mid] <= customer` thì dịch `lo = mid + 1`, ngược lại dịch `hi = mid - 1`.

## 8. Năm bộ dữ liệu thử và kết quả

| Trường hợp | Orders | Customer | Mong đợi | Kết quả chạy |
|---|---|---|---|---|
| List rỗng | `[]` | KH03 | `[]` | `[]` |
| Nhỏ hơn mọi mã | `[("KH03","A"), ("KH05","B")]` | KH00 | `[]` | `[]` |
| Lớn hơn mọi mã | `[("KH03","A"), ("KH05","B")]` | KH99 | `[]` | `[]` |
| Nhiều đơn ở giữa | KH01/A, KH03/B, KH03/C, KH03/D, KH05/E | KH03 | `[B,C,D]` | `[B,C,D]` |
| Nhiều đơn ở cuối | KH01/A, KH03/B, KH07/F, KH07/G | KH07 | `[F,G]` | `[F,G]` |

Các kết quả trên được xác nhận bằng bộ kiểm thử `pytest` trong thư mục `tests`.

## 9. Kết quả chạy kịch bản đề bài

```text
KH03 -> ['GH10047', 'GH10052', 'GH10088']
KH01 -> ['GH10021']
KH04 -> []
KH07 -> ['GH10160', 'GH10194']
```
