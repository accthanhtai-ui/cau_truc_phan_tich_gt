# PHÂN TÍCH – Viettel Tower Access Log CLI

## 1. Mô tả dữ liệu

Mỗi lượt quẹt là một list gồm hai phần tử:

- Mã thẻ: dạng `VT` và 4 chữ số, ví dụ `VT1024`.
- Thời điểm: số nguyên là tổng số phút tính từ 00:00. Ví dụ `485` tương ứng `08:05`.

Danh sách nhật ký được lưu theo thứ tự thời gian tăng dần. Khi ghi lượt mới, chương trình chỉ thêm vào cuối nếu thời gian không sớm hơn lượt cuối.

## 2. Input/Output của từng chức năng

### Chức năng 1 – Xem các lượt gần nhất

**Input:** số lượt cần xem `k`, phải là số nguyên dương.

**Output:** tối đa k lượt mới nhất, in theo thứ tự mới nhất trước, định dạng `<i>. <HH:MM> | <mã thẻ>`.

- Nếu k lớn hơn số lượt đang có, in toàn bộ nhật ký theo thứ tự mới nhất trước.
- Nếu k không phải số nguyên dương, in `Lỗi: Số lượt phải là số nguyên dương`.
- Nhật ký rỗng: in `Chưa có lượt quẹt nào.`

### Chức năng 2 – Ghi lượt quẹt mới

**Input:** mã thẻ và giờ quẹt theo dạng `HH:MM`.

**Output:** nếu hợp lệ, chuyển giờ thành số phút và thêm lượt vào cuối nhật ký.

Các trường hợp lỗi:
- Mã thẻ không đúng dạng `VT` + 4 chữ số: `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`.
- Giờ sai định dạng hoặc ngoài khoảng 00:00–23:59: `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`.
- Giờ mới sớm hơn giờ lượt cuối: `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)`.
- Giờ bằng giờ lượt cuối vẫn được chấp nhận.

Khi có lỗi, nhật ký không bị thay đổi.

### Chức năng 3 – Tra cứu

**Tra số lượt của một thẻ**
- Input: mã thẻ.
- Output: `Thẻ VT1024 quẹt 3 lượt.`
- Mã thẻ sai định dạng thì báo `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`.

**Tìm giờ đông nhất**
- Input: không cần nhập.
- Output: dạng `Giờ đông nhất: 08:00-08:59 với 3 lượt.`
- Nếu nhiều giờ có cùng số lượt, chọn giờ sớm hơn.
- Nhật ký rỗng: chương trình thông báo chưa có lượt quẹt.

### Chức năng 4 – Đo hiệu năng

Chương trình tạo nhật ký giả lập với n = 20.000, 40.000 và 80.000 lượt. Dùng `timeit` đo một lần gọi cho thao tác đếm theo mã thẻ và tìm giờ đông nhất. Dữ liệu giả lập được tạo trước, không tính thời gian tạo dữ liệu vào thời gian tra cứu.

Để giảm ảnh hưởng của lần chạy đầu, mỗi thao tác được làm nóng trước. Sau đó lấy trung vị của ba phép đo; mỗi phép đo chỉ gọi hàm đúng một lần.

**Số đo thực tế trên môi trường chạy bài: Python 3.13.5**

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---:|---:|---:|
| 20.000 | 0.50 | 0.80 |
| 40.000 | 0.76 (x1.5) | 1.74 (x2.2) |
| 80.000 | 1.45 (x1.9) | 3.27 (x1.9) |

Khi n tăng gấp đôi, thời gian hai thao tác nhìn chung cũng tăng xấp xỉ gấp đôi. Kết quả phù hợp với độ phức tạp O(n). Tỉ lệ thực tế không đúng chính xác 2,0 vì thời gian đo rất ngắn và còn chịu ảnh hưởng của bộ lập lịch hệ điều hành, CPU, bộ nhớ đệm, tiến trình nền và sai số đo. Không nên kết luận chỉ từ một lần chạy; nên đo nhiều lần trong điều kiện tương tự và so sánh trung vị hoặc trung bình.

### Chức năng 5 – Thoát

Khi chọn `5`, in `Đã lưu nhật ký. Tạm biệt!` rồi kết thúc chương trình.

## 3. Luồng xử lý tổng quát

1. Gọi `make_logs()` để lấy bản sao nhật ký mẫu.
2. In menu chính và nhận lựa chọn.
3. Gọi hàm xử lý tương ứng trong `quet_the.py`.
4. Nếu dữ liệu nhập sai, hàm nghiệp vụ phát sinh `ValueError`; `main.py` bắt lỗi và in thông báo, chương trình tiếp tục chạy.
5. Sau khi xử lý xong, quay lại menu chính.
6. Chỉ kết thúc khi người dùng chọn `5`.

Các hàm nghiệp vụ không gọi `input()` hoặc `print()`. Việc nhập dữ liệu và hiển thị kết quả được đặt trong `main.py`.

## 4. Phân tích Big-O

Gọi n là tổng số lượt quẹt trong nhật ký, k là số lượt người dùng muốn xem.

| Thao tác | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---:|---:|---|
| Xem k lượt gần nhất | O(min(k, n)) | O(min(k, n)) | Cắt phần cuối danh sách rồi đảo thứ tự để tạo kết quả mới |
| Ghi lượt mới | O(1) trung bình (amortized) | O(1) | Thêm một phần tử vào cuối list |
| Đếm lượt theo thẻ | O(n) | O(1) | Duyệt danh sách một lần, chỉ giữ biến đếm |
| Tìm giờ đông nhất | O(n) | O(1) | Duyệt n lượt và dùng mảng đếm cố định 24 phần tử |

### Vì sao giờ đông nhất dùng bộ nhớ O(1)?

Một ngày chỉ có 24 giờ. Hàm `busiest_hour()` tạo mảng 24 ô, mỗi ô lưu số lượt trong một giờ. Kích thước mảng không phụ thuộc n, nên bộ nhớ phụ là O(24), tương đương O(1). Hàm duyệt nhật ký một lần để cộng số lượt vào đúng ô giờ.

Sau khi đếm xong, hàm duyệt 24 ô theo thứ tự từ 0 đến 23. Chỉ cập nhật khi số lượt lớn hơn số lớn nhất hiện tại, vì vậy nếu bằng nhau thì giờ sớm hơn được giữ lại.

## 5. Xử lý các bẫy dữ liệu

- **Giờ sai:** dùng kiểm tra định dạng đúng hai chữ số giờ, dấu hai chấm và hai chữ số phút; sau đó kiểm tra giờ 0–23, phút 0–59.
- **Giờ lùi:** so sánh số phút mới với lượt cuối. Chỉ thêm khi giờ mới lớn hơn hoặc bằng giờ trước.
- **Mã thẻ sai:** kiểm tra đúng mẫu `VT` và bốn chữ số; chuẩn hóa chữ hoa để `vt1024` vẫn được nhận.
- **Số lượt sai:** chỉ chấp nhận chuỗi chữ số biểu diễn số nguyên dương.
- **k lớn hơn số lượt:** phép cắt danh sách tự trả về toàn bộ phần tử hiện có.
- **Đồng hạng giờ đông nhất:** duyệt giờ tăng dần và chỉ cập nhật khi số lượt lớn hơn, nên ưu tiên giờ sớm.
- **Dữ liệu lớn:** hai hàm tra cứu đều duyệt tuyến tính một lần; `busiest_hour()` chỉ dùng mảng 24 phần tử cố định.
- **Menu sai:** menu phụ in `Lựa chọn không hợp lệ.`; menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
