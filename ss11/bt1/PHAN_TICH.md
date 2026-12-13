# PHÂN TÍCH – ĐỀ 1: SAPO PRINT TEMPLATE CLI

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem mẫu | Không có | In lần lượt các mẫu trong danh sách |
| Thêm mẫu | Chuỗi mẫu in | Thêm nếu không rỗng, không quá 200 ký tự và ngoặc hợp lệ; ngược lại báo lỗi |
| Kiểm tra | Chuỗi mẫu và chế độ 1 hoặc 2 | Chế độ 1: `Hợp lệ` / `Không hợp lệ`; chế độ 2: kết quả hoặc lỗi kèm vị trí |
| Thoát | Lựa chọn 4 | Kết thúc vòng lặp |

Mẫu được `strip()` trước khi kiểm tra nên vị trí 1 bắt đầu từ ký tự đầu tiên sau khi bỏ khoảng trắng hai đầu.

## 2. Luồng xử lý

1. Tạo danh sách mẫu bằng `make_templates()`.
2. Hiện menu trong vòng lặp.
3. Nhận lựa chọn; lựa chọn sai chỉ báo lỗi rồi quay lại menu.
4. Khi thêm/kiểm tra, gọi hàm nghiệp vụ. Hàm nghiệp vụ chỉ nhận dữ liệu và trả kết quả, không tự nhập hoặc in.
5. `check_template` duyệt chuỗi từ trái sang phải. Gặp dấu `"` thì bật/tắt trạng thái trong chuỗi; mọi dấu ngoặc bên trong chuỗi được bỏ qua.
6. Gặp ngoặc mở thì đẩy ký tự và vị trí vào `LinkedStack`. Gặp ngoặc đóng thì kiểm tra đỉnh ngăn xếp: rỗng là không có ngoặc mở; khác loại là không khớp; đúng loại thì lấy phần tử ra.
7. Kết thúc chuỗi: ưu tiên báo nháy kép chưa đóng, sau đó báo ngoặc mở còn lại ở đỉnh stack (ngoặc mở gần cuối nhất).

## 3. Chạy tay check_template

### Với `Giảm (10%]`

| Ký tự | Xử lý | Ngăn xếp (đáy → đỉnh) |
|---|---|---|
| G, i, ả, m, khoảng trắng | Bỏ qua | Rỗng |
| `(` vị trí 6 | Push `(`, 6 | (`(`, 6) |
| 1, 0, % | Bỏ qua | (`(`, 6) |
| `]` vị trí 10 | Đỉnh là `(`, không khớp `]` | (`(`, 6) |

Kết quả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

### Với `([)]`

| Ký tự | Xử lý | Ngăn xếp (đáy → đỉnh) |
|---|---|---|
| `(` vị trí 1 | Push | `(` |
| `[` vị trí 2 | Push | `(`, `[` |
| `)` vị trí 3 | Đỉnh `[` không khớp `)` | `(`, `[` |

Kết quả lỗi đầu tiên tại vị trí 3. Không cần duyệt tiếp đến `]`.

## 4. Các bẫy dữ liệu

- `([)]`: sai thứ tự lồng nhau dù số ngoặc mở/đóng bằng nhau; stack phát hiện ngay tại vị trí 3.
- `"{ " "}"` (ngoặc nằm trong dấu nháy kép): ngoặc bị bỏ qua, chuỗi hợp lệ nếu nháy kép đóng đủ.
- Nháy kép không đóng: lưu vị trí dấu `"` mở và báo vị trí đó.
- `a)(`: gặp `)` ở vị trí 2 khi stack rỗng nên báo ngay; không đợi đến cuối để báo `(`.
- `{[(`: còn nhiều ngoặc mở; đỉnh stack là `(` ở vị trí 3 nên báo vị trí 3.
- Mẫu rỗng hoặc dài hơn 200 ký tự: từ chối khi thêm; nhập menu sai thì thông báo và tiếp tục chạy.

## 5. Độ phức tạp

Gọi n là số ký tự của mẫu:
- Thời gian: `O(n)`, mỗi ký tự được duyệt đúng một lần; thao tác push/pop/peek của stack liên kết là `O(1)`.
- Bộ nhớ phụ: `O(n)` trong trường hợp xấu nhất.
- Stack lớn nhất khi chuỗi có toàn ngoặc mở liên tiếp, ví dụ `{[({[...`, vì chưa có ngoặc đóng để lấy phần tử ra.

Chỉ đếm số ngoặc không đủ vì không kiểm tra được thứ tự lồng nhau. Ví dụ `([)]` có số ngoặc mở và đóng bằng nhau nhưng ngoặc đóng `)` lại gặp `[` ở đỉnh stack.
