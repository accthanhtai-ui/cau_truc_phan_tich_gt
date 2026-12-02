# Bài tập 2 – Phân tích và thiết kế định dạng tiền

## 1. Input / Output

### `format_money(amount)`

- **Input:** `amount` là số nguyên (`int`), có thể dương, bằng 0 hoặc âm.
- **Output:** chuỗi (`str`) có dấu chấm giữa các nhóm ba chữ số; số âm có dấu `-` ở đầu.
- Ví dụ thường: `1234567` → `"1.234.567"`, `45000` → `"45.000"`.
- Bẫy 1: `0`, `7`, `950` lần lượt → `"0"`, `"7"`, `"950"`.
- Bẫy 2: `1005` → `"1.005"`; `1000005` → `"1.000.005"`.
- Bẫy 3: `-1500000` → `"-1.500.000"`; `-999` → `"-999"`.
- Bẫy 4: `2500000000` → `"2.500.000.000"`.

### `receipt_line(name, amount)`

- **Input:** `name` là chuỗi (`str`), `amount` là số nguyên (`int`).
- **Output:** chuỗi biên lai (`str`) theo mẫu `Chuyển tiền cho <tên>: <tiền>đ`.
- Tên có khoảng trắng thừa được chuẩn hóa còn một dấu cách giữa các từ.
- Tên rỗng hoặc chỉ có dấu cách dùng `"Không rõ người nhận"`.

## 2. Ba câu hỏi kiểm tra đệ quy

1. **Trường hợp cơ sở:** với `format_money`, nếu trị tuyệt đối của số tiền nhỏ hơn 1000 thì trả về chuỗi số đó, không cần dấu chấm.
2. **Phần ghép:** với số từ 1000 trở lên, định dạng đệ quy `amount // 1000`, sau đó nối `"."` và `amount % 1000` được chuyển thành chuỗi đủ 3 chữ số.
3. **Tiến về cơ sở:** mỗi lần gọi đệ quy chia phần đầu cho 1000, làm số chữ số giảm ít nhất 3; cuối cùng phần đầu nhỏ hơn 1000.

`receipt_line` không dùng đệ quy; hàm gọi `format_money` để định dạng số tiền.

## 3. Chạy tay `format_money(1005000)`

| Lời gọi | Phần đầu `// 1000` | Ba chữ số cuối `% 1000` |
|---:|---:|---:|
| `format_money(1005000)` | `1005` | `000` |
| `format_money(1005)` | `1` | `005` |
| `format_money(1)` | Nhỏ hơn 1000 – trường hợp cơ sở | – |

Khi quay lui:

1. `format_money(1)` trả `"1"`.
2. `format_money(1005)` ghép `"1" + "." + "005"` → `"1.005"`.
3. `format_money(1005000)` ghép `"1.005" + "." + "000"` → `"1.005.000"`.

Cách viết nhanh sai thường ghép phần đầu đã định dạng với phần dư bằng `str(amount % 1000)` nhưng **không đệm đủ ba chữ số**. Với `1005000`, nếu các nhóm cuối bị bỏ số 0 đầu, chuỗi bị ghép thành `"1.5.0"` thay vì `"1.005.000"`.

## 4. Xử lý số âm

Xử lý số âm **trước khi đệ quy**: trả dấu `"-"` cộng với kết quả định dạng của `-amount`. Nhờ vậy phần chia nhóm chỉ làm việc với số không âm; dấu âm không bị đưa vào giữa các nhóm và trường hợp cơ sở đơn giản hơn.

## 5. Số lời gọi và nguy cơ `RecursionError`

Với số có `d` chữ số, mỗi lần đệ quy bỏ đi khoảng 3 chữ số, nên số lời gọi xấp xỉ `ceil(d / 3)` (tính cả lời gọi cơ sở). Số chữ số của số nguyên Python bị giới hạn thực tế bởi bộ nhớ và thiết lập chuyển đổi số nguyên/chuỗi; với số tiền thông thường, độ sâu này rất nhỏ, không đáng lo `RecursionError`.

## 6. Có thể làm bằng chuỗi mà không đệ quy không?

Có. Chuyển `amount` thành chuỗi rồi chèn dấu chấm từ phải sang không cần đệ quy.

- **Ưu điểm:** cách làm trực tiếp, dễ hiểu và không phụ thuộc độ sâu đệ quy.
- **Nhược điểm:** phải tự duyệt/chia chuỗi theo nhóm; cần xử lý riêng dấu âm và số 0 đầu nhóm. Đề bài hiện tại yêu cầu `format_money` phải dùng đệ quy nên không chọn cách này.

## 7. Bộ dữ liệu kiểm thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `0` | `"0"` | `"0"` |
| `950` | `"950"` | `"950"` |
| `1005` | `"1.005"` | `"1.005"` |
| `1000005` | `"1.000.005"` | `"1.000.005"` |
| `-1500000` | `"-1.500.000"` | `"-1.500.000"` |
| `2500000000` | `"2.500.000.000"` | `"2.500.000.000"` |
| `receipt_line("  Nguyễn   Văn An ", 1005000)` | `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"` | `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"` |
| `receipt_line("   ", 20000)` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` |

## 8. Độ phức tạp

Gọi `d` là số chữ số của số tiền. Mỗi tầng đệ quy xử lý một nhóm ba chữ số, nên có `O(d)` tầng và tổng thời gian là `O(d)` (các phép nối chuỗi cũng tạo ra tổng lượng ký tự tỷ lệ tuyến tính theo độ dài kết quả).

Nếu biểu diễn theo giá trị số tiền `n`, số chữ số `d = floor(log10(n)) + 1`, do đó thời gian cũng có thể ghi là `O(log n)`. Hai cách ghi tương đương vì số chữ số tăng theo logarit của giá trị số.

## 9. Cách chạy

```bash
python dinh_dang_tien.py
python kiem_tra.py
```
