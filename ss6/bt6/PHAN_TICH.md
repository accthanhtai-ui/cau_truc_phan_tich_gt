# PHÂN TÍCH BÀI 6 – INSERT TRÊN MẢNG ĐỘNG

## 1. Chạy tay mã cũ và xác định lỗi

Ban đầu sau ba lần `append`:
- `_data = ['Đón khách', 'Bến Thành', 'Sân bay', None]`
- `_size = 3`, `_capacity = 4`.

Mã cũ dịch từ trái sang phải với `range(index, _size)`:

| Lượt | j | Lệnh | `_data` sau lượt |
|---|---:|---|---|
| 1 | 1 | `_data[2] = _data[1]` | `['Đón khách', 'Bến Thành', 'Bến Thành', None]` |
| 2 | 2 | `_data[3] = _data[2]` | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Bến Thành']` |

Ở lượt 1, ô 2 bị ghi đè bởi `"Bến Thành"` trước khi `"Sân bay"` được chuyển đi. Vì vậy `"Sân bay"` mất. Lượt 2 tiếp tục chép bản sao `"Bến Thành"` sang ô 3.

## 2. Vòng dịch đúng chiều

Dịch từ cuối về đầu: `j` chạy từ `_size` xuống `index + 1`, mỗi bước gán `_data[j] = _data[j - 1]`.

Với chèn `"Chợ Lớn"` tại chỉ số 1:

| Lượt | j | Lệnh | `_data` sau lượt |
|---|---:|---|---|
| 1 | 3 | `_data[3] = _data[2]` | `['Đón khách', 'Bến Thành', 'Sân bay', 'Sân bay']` |
| 2 | 2 | `_data[2] = _data[1]` | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Sân bay']` |

Sau đó ghi `_data[1] = "Chợ Lớn"`:
`['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Sân bay']`.

Có đúng `3 - 1 = 2` tham chiếu được dịch, nên `moves = 2`.

## 3. Vì sao mã cũ báo IndexError?

Sau lần chèn đầu, `_size` tăng từ 3 lên 4 nhưng `_capacity` vẫn là 4. Ở lần chèn thứ hai, mã cũ không gọi `_resize`. Nó cố ghi vào `_data[4]`, trong khi các chỉ số hợp lệ chỉ từ 0 đến 3, nên phát sinh `IndexError: list assignment index out of range`.

Trạng thái ngay trước lần chèn thứ hai: `_size = 4`, `_capacity = 4`.

## 4. Chuẩn hóa chỉ số

Mã cũ chỉ xử lý `index > _size`; nó không chuẩn hóa chỉ số âm. Vì vậy `index = -1` bị dùng trực tiếp làm chỉ số Python (ô cuối), không phải vị trí trước điểm cuối như yêu cầu.

Theo đặc tả:
- `index = -1` → `max(0, len + (-1)) = len - 1`, tức chèn trước điểm cuối.
- `index = -99` với danh sách ngắn → `max(0, len - 99) = 0`, tức chèn đầu.
- `index > len` → `len`, tức chèn cuối.

## 5. Số tham chiếu cần dịch với lộ trình 6 điểm

Số lần dịch là `n - i` sau khi chuẩn hóa chỉ số `i`.

| Vị trí chèn | Số tham chiếu dịch | Giải thích |
|---|---:|---|
| Chỉ số 0 | 6 | Dịch cả 6 điểm |
| Chỉ số 2 | 4 | Dịch các điểm từ vị trí 2 đến 5 |
| `len` = 6 | 0 | Chèn cuối, không cần dịch |

- Xấu nhất: chèn đầu danh sách → `O(n)`.
- Tốt nhất: chèn cuối → `O(1)` (không tính chi phí mở rộng; nếu phải mở rộng thì thao tác đó tốn `O(n)`).

## 6. Bộ dữ liệu thử

| Trường hợp | Dữ liệu / thao tác | Kết quả mong đợi |
|---|---|---|
| Lộ trình rỗng | `Route(); insert(0, "A")` | `['A']` |
| Chèn khi đầy | Sức chứa 1, có `['A']`; `insert(0, "B")` | `['B', 'A']`, capacity tăng lên 2 |
| Chỉ số âm | `['A','B','C']; insert(-1, 'X')` | `['A','B','X','C']` |
| Chỉ số vượt | `['A','B']; insert(99, 'Z')` | `['A','B','Z']` |

## 7. Kết luận

Cần chuẩn hóa chỉ số, mở rộng vùng nhớ trước khi ghi, rồi dịch tham chiếu từ phải sang trái. Không dùng `list.insert` hay thao tác cắt trên `_data`; việc dịch được thực hiện trực tiếp bằng vòng lặp.
