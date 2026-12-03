# Bài tập 3 – J&T Waybill Check CLI

## 1. Input/Output

| Chức năng | Input | Output / trường hợp lỗi |
|---|---|---|
| Kiểm tra một mã | Chuỗi mã vận đơn | In mã chuẩn hóa và kết luận hợp lệ hoặc sai chữ số kiểm tra. Sai dạng in `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`. |
| Tính mã mới | 9 chữ số đầu | In `Mã đầy đủ: JT...`; nếu không đủ/không phải số thì báo lỗi nhập. |
| Nhận đơn | Mã và tên người nhận | Thêm đơn nếu đúng dạng, đúng Luhn, chưa tồn tại và có tên. Các trường hợp sai trả thông báo lỗi tương ứng. |
| Kiểm tra lô | Các mã phân cách dấu phẩy | In số mã hợp lệ trên tổng số; chỉ in `Mã sai` khi có mã sai, thứ tự được giữ nguyên. Lô rỗng cho kết quả 0/0. |
| Xem đơn | Không có | Hiển thị các đơn đã nhận; danh sách rỗng thì báo chưa có đơn. |
| Thoát | Chọn 5 | Kết thúc chương trình. |

## 2. Luồng chương trình

Lặp menu chính đến khi chọn 5. Chọn 1 mở menu phụ; chọn 2 nhận mã và người nhận rồi gọi hàm nghiệp vụ; chọn 3 tách lô mã và lọc mã sai; chọn 4 hiển thị dữ liệu. Lựa chọn ngoài phạm vi in thông báo lỗi và quay lại menu.

## 3. Đệ quy

- `clean(text)`: cơ sở là chuỗi rỗng, trả `""`. Bước đệ quy xử lý ký tự đầu rồi gọi lại với `text[1:]`; bỏ dấu cách/gạch ngang và viết hoa ký tự khác. Dừng vì mỗi lần chuỗi ngắn đi một ký tự.
- `luhn_sum(digits, double_first)`: cơ sở là chuỗi rỗng, tổng bằng 0. Lấy chữ số cuối, có thể nhân đôi rồi trừ 9 nếu lớn hơn 9; gọi lại với phần còn lại và đảo cờ. Dừng khi không còn chữ số.
- `invalid_codes(codes)`: cơ sở là danh sách rỗng. Lọc phần tử đầu, đệ quy xử lý phần còn lại, ghép mã sai vào đầu kết quả nếu cần. Dừng khi danh sách hết.

### Chạy tay `luhn_sum("8402193752", False)`

Đọc từ phải sang trái. `False` nghĩa là chữ số đầu tiên tính từ phải không nhân đôi.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng | Cờ tầng kế |
|---:|---:|---|---:|---|
| 1 | 2 | Không | 2 | True |
| 2 | 5 | Có: 10 → 1 | 1 | False |
| 3 | 7 | Không | 7 | True |
| 4 | 3 | Có: 6 | 6 | False |
| 5 | 9 | Không | 9 | True |
| 6 | 1 | Có: 2 | 2 | False |
| 7 | 2 | Không | 2 | True |
| 8 | 0 | Có: 0 | 0 | False |
| 9 | 4 | Không | 4 | True |
| 10 | 8 | Có: 16 → 7 | 7 | False |

Tổng = 40, chia hết cho 10 nên mã hợp lệ.

## 4. Chi phí tạo chuỗi của `clean`

Mỗi tầng tạo lát cắt `text[1:]` có độ dài lần lượt `n-1, n-2, ..., 1, 0`. Tổng số ký tự cần chép là:

`(n-1) + (n-2) + ... + 1 = n(n-1)/2`.

Vì vậy tổng chi phí thời gian do cắt chuỗi là **O(n²)**; độ sâu ngăn xếp đệ quy là O(n). Với chuỗi rất dài, cách đệ quy này không tối ưu và có thể chạm giới hạn đệ quy.
