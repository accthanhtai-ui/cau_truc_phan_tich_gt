# PHÂN TÍCH – TGDĐ Sales Board CLI

## 1. Dữ liệu và mục tiêu

Mỗi nhân viên được lưu bằng một list gồm ba phần tử:

- Mã nhân viên, ví dụ `NV01`.
- Họ tên.
- Doanh số tháng, đơn vị triệu đồng.

Bảng `staff` là dữ liệu gốc. Khi xem xếp hạng, chương trình chỉ tạo danh sách mới để hiển thị; không thay đổi thứ tự bảng gốc.

## 2. Phân tích Input/Output từng chức năng

### Chức năng 1 – Xem bảng doanh số

**Input:** lựa chọn cách xem: `1` theo thứ tự bảng hoặc `2` xếp hạng.

**Output:**
- Chọn `1`: in nhân viên theo thứ tự đang lưu.
- Chọn `2`: in doanh số giảm dần. Nếu hai người bằng doanh số, người đứng trước trong bảng gốc được xếp trước.
- Bảng rỗng: in `Chưa có nhân viên nào.`
- Lựa chọn khác: in `Lựa chọn không hợp lệ.`

### Chức năng 2 – Cập nhật nhân viên

**Cộng doanh số:**
- Input: mã nhân viên và doanh số đơn mới.
- Thành công: cộng số tiền vào doanh số cũ và in nhân viên vừa cập nhật.
- Không có mã: báo `Lỗi: Không có nhân viên <MÃ>`.
- Doanh số không phải số nguyên dương: báo `Lỗi: Doanh số phải là số nguyên dương`.
- Nếu dữ liệu sai, bảng không bị thay đổi.

**Xóa nhân viên:**
- Input: mã nhân viên.
- Thành công: xóa đúng nhân viên, giữ nguyên thứ tự các nhân viên còn lại.
- Không có mã: báo `Lỗi: Không có nhân viên <MÃ>`.

Mã nhân viên được so sánh không phân biệt chữ hoa/chữ thường và bỏ khoảng trắng ở hai đầu.

### Chức năng 3 – Cao nhất và thấp nhất

**Input:** không cần nhập thêm dữ liệu.

**Output:** in hai dòng `Cao nhất: ...` và `Thấp nhất: ...`. Nếu bằng doanh số, chọn người xuất hiện trước trong bảng. Nếu bảng rỗng, in `Chưa có nhân viên nào.`

### Chức năng 4 – Thống kê

**Thống kê KPI:**
- Input: ngưỡng KPI là số nguyên dương.
- Output: đếm nhân viên có doanh số lớn hơn hoặc bằng ngưỡng, theo dạng `Đạt KPI 100 triệu: 2/5 nhân viên.`
- Ngưỡng sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`.

**Doanh số trung bình:**
- Input: không cần nhập thêm.
- Output: tính tổng doanh số chia số nhân viên, làm tròn hiển thị một chữ số thập phân và dùng dấu phẩy, ví dụ `Doanh số trung bình: 104,0 triệu.`
- Bảng rỗng: in `Chưa có nhân viên nào.`, không thực hiện phép chia.

### Chức năng 5 – Thoát

Khi nhập `5`, in `Đã chốt bảng doanh số. Tạm biệt!` rồi kết thúc vòng lặp.

Menu chính nhận giá trị ngoài 1–5 thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Luồng chương trình

1. Gọi `make_staff()` để tạo bản sao dữ liệu mẫu.
2. Hiển thị menu chính.
3. Nhận lựa chọn và gọi chức năng tương ứng.
4. Trong từng chức năng, kiểm tra bảng rỗng hoặc dữ liệu nhập trước khi xử lý.
5. Sau khi xử lý xong, quay lại menu chính.
6. Chỉ kết thúc khi người dùng chọn `5`.

Các hàm trong `doanh_so.py` chỉ xử lý dữ liệu và trả kết quả hoặc báo `ValueError`; việc nhập và in được thực hiện ở `main.py`.

## 4. Xếp hạng: `sort()` và `sorted()`

- `list.sort()` sắp xếp trực tiếp list đang có. Cách này làm thay đổi thứ tự bảng gốc, không phù hợp vì thứ tự bảng được dùng làm dữ liệu chấm công.
- `sorted()` tạo và trả về một list mới, không làm thay đổi list ban đầu. Vì vậy bài này dùng `sorted(staff, key=..., reverse=True)`.

Python sort ổn định (stable), nghĩa là các phần tử có khóa bằng nhau vẫn giữ thứ tự tương đối ban đầu. Do đó NV02 đứng trước NV04 khi cùng đạt 95 triệu.

`sorted()` cần bộ nhớ phụ để tạo danh sách mới; độ phức tạp thời gian trung bình và trường hợp xấu thường được mô tả là O(n log n), bộ nhớ phụ O(n) cho danh sách kết quả.

## 5. Tìm cao nhất và thấp nhất trong một lượt

Hàm `best_and_worst()` khởi tạo cả hai kết quả bằng nhân viên đầu tiên. Sau đó duyệt lần lượt các nhân viên còn lại:
- Nếu doanh số lớn hơn mức cao nhất hiện tại thì cập nhật người cao nhất.
- Nếu doanh số nhỏ hơn mức thấp nhất hiện tại thì cập nhật người thấp nhất.
- Chỉ dùng dấu `>` và `<`, không dùng `>=` hoặc `<=`, nên khi bằng nhau người đứng trước được giữ lại.

**Độ phức tạp:**
- Thời gian: O(n), vì mỗi nhân viên được xét đúng một lần.
- Bộ nhớ phụ: O(1), chỉ dùng hai biến tham chiếu đến nhân viên cao nhất và thấp nhất.

Nếu sắp xếp toàn bộ rồi lấy phần tử đầu và cuối, thời gian là O(n log n), đồng thời cần bộ nhớ phụ cho danh sách đã sắp xếp. Cách một lượt duyệt nhanh hơn và phù hợp với bảng có hàng trăm nghìn nhân viên.

## 6. Xử lý các bẫy dữ liệu

- Doanh số bằng nhau: `sorted()` ổn định; tìm cao/thấp chỉ cập nhật khi lớn hơn hoặc nhỏ hơn nghiêm ngặt.
- Mã không tồn tại: hàm tìm trả `None`, hàm cập nhật/xóa báo `ValueError` với đúng nội dung.
- Số nhập sai: dùng `parse_positive()` để kiểm tra số nguyên dương trước khi cập nhật dữ liệu.
- Bảng rỗng: các chức năng xem, cao/thấp và thống kê kiểm tra trước, không chia cho 0.
- Menu sai: menu phụ và menu chính in hai thông báo riêng theo yêu cầu.
