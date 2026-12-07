# PHÂN TÍCH – PHARMACITY ORDER CLEANUP CLI

## 1. Input/Output và luồng chức năng

| Chức năng | Input | Xử lý | Output |
|---|---|---|---|
| Xem danh sách | `orders` | Duyệt từ đầu đến cuối | In từng mã, trạng thái, số tiền; rỗng thì báo danh sách trống |
| Nhận đơn | Mã `PC` + 4 số, số tiền nguyên dương | Chuẩn hóa mã thành chữ hoa, kiểm tra rồi thêm `[mã, MOI, tiền]` | Thành công: `Đã nhận đơn.`; sai mã/tiền: thông báo lỗi |
| Hủy đơn | Mã đơn | Duyệt toàn bộ, đổi mọi đơn cùng mã đang `MOI` thành `HUY` | `Đã hủy k đơn.`; không có đơn MOI phù hợp thì báo lỗi |
| Bỏ đơn hủy | Danh sách đơn | Dồn các đơn `MOI` về đầu theo thứ tự cũ, xóa phần đuôi một lần | Số đơn bị bỏ và số đơn còn |
| Gộp trùng liền nhau | Danh sách đơn | So sánh từng đơn với đơn cuối đã giữ | Số bản trùng bị bỏ và số đơn còn |
| Đảo thứ tự | Danh sách đơn | Hoán đổi hai đầu, tiến dần vào giữa | Thông báo hoàn tất |

Luồng chính: tạo dữ liệu mẫu → lặp menu → đọc lựa chọn → gọi hàm nghiệp vụ → in kết quả → chỉ dừng khi chọn 5. Hàm nghiệp vụ không đọc/ghi màn hình.

## 2. Các trường hợp biên

- Danh sách rỗng: xem danh sách báo trống; bỏ/gộp/đảo đều không lỗi.
- Một đơn: gộp không bỏ gì, đảo giữ nguyên.
- `A, B, A`: không gộp vì hai bản A không đứng cạnh nhau.
- Nhiều bản trùng liền nhau: giữ bản đầu, bỏ các bản kế tiếp.
- Mã sai định dạng hoặc số tiền không phải số nguyên dương: từ chối, chương trình tiếp tục.
- Hủy mã không tồn tại hoặc đã HUY: báo không tìm thấy đơn đang MOI.
- Menu chính/menu phụ sai: báo lỗi và quay lại menu.
- Dữ liệu lớn: các thao tác dọn danh sách duyệt tuyến tính, không xóa từng phần tử ở giữa.

## 3. Chạy tay `compact` trên 9 đơn mẫu

Dữ liệu đầu: `[PC1001 MOI, PC1002 HUY, PC1003 MOI, PC1003 MOI, PC1003 MOI, PC1004 MOI, PC1005 MOI, PC1005 MOI, PC1006 HUY]`.

Quy ước: `doc` là chỉ số đọc, `ghi` là chỉ số ghi tiếp theo (đều tính từ 0). Mỗi khi gặp `MOI`, gán `orders[ghi] = orders[doc]`, tăng số lần gán rồi tăng `ghi`.

| Bước | doc | ghi trước gán | Giá trị đọc | List sau bước |
|---:|---:|---:|---|---|
| 1 | 0 | 0 | PC1001 MOI | `[PC1001, PC1002, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006]` |
| 2 | 1 | – | PC1002 HUY, bỏ qua | Không đổi |
| 3 | 2 | 1 | PC1003 MOI | `[PC1001, PC1003, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006]` |
| 4 | 3 | 2 | PC1003 MOI | `[PC1001, PC1003, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006]` |
| 5 | 4 | 3 | PC1003 MOI | `[PC1001, PC1003, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006]` |
| 6 | 5 | 4 | PC1004 MOI | `[PC1001, PC1003, PC1003, PC1003, PC1004, PC1004, PC1005, PC1005, PC1006]` |
| 7 | 6 | 5 | PC1005 MOI | `[PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` |
| 8 | 7 | 6 | PC1005 MOI | `[PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` |
| 9 | 8 | – | PC1006 HUY, bỏ qua | Không đổi |

Có 7 lần gán (mỗi đơn MOI được ghi một lần). Sau đó xóa phần đuôi từ chỉ số 7: kết quả `[PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005]`, còn 7 đơn. `drop_cancelled` trả về 2. (Bảng trên minh họa `compact` trên đúng dữ liệu mẫu; thao tác gộp trùng là chức năng riêng.)

## 4. So sánh cách bỏ đơn HUY

- `remove` trong vòng lặp: mỗi lần xóa ở vị trí k phải dịch các phần tử phía sau sang trái. Trường hợp xấu có thể dịch tổng cộng gần `n + (n-1) + ... + 1 = O(n²)` phần tử. Với 200.000 đơn có thể rất chậm.
- Dồn tại chỗ: đọc mỗi phần tử một lần, ghi các đơn cần giữ vào đầu, sau đó `del orders[ghi:]` đúng một lần. Phần dồn là `O(n)`, cắt đuôi là `O(n)` hoặc ít hơn; tổng `O(n)`, bộ nhớ phụ `O(1)`.
- `del orders[ghi:]` chấp nhận được vì chỉ xóa một đoạn liên tiếp ở cuối sau khi đã dồn xong; không phải liên tục dịch phần tử ở giữa danh sách.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `compact`, `drop_cancelled` | O(n) | O(1) |
| `merge_duplicates` | O(n) | O(1) |
| `reverse_in_place` | O(n) | O(1) |
| `cancel_order` | O(n) | O(1) |
