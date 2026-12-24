# PHÂN TÍCH – BT2: Viettel Post Manifest CLI

## 1. Dữ liệu và Input/Output

Mỗi bưu cục được biểu diễn bằng `(tên_bưu_cục, danh_sách_bưu_phẩm)`. Mỗi bưu phẩm là tuple `(giờ_nhận, mã)`. Các danh sách con luôn được giữ theo giờ tăng dần.

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem bưu cục | Không có | In tên và số bưu phẩm từng bưu cục |
| Nhận bưu phẩm | Số bưu cục, mã, giờ | Thêm nếu mọi kiểm tra hợp lệ và giờ không sớm hơn phần tử cuối |
| Bảng kê chung | Không có | Trộn các danh sách, in bảng kê và tổng số phép so sánh |
| Lọc khung giờ | Giờ bắt đầu, kết thúc | In các bưu phẩm trong khoảng đóng `[bắt_đầu, kết_thúc]`; không có thì in thông báo riêng |
| Thoát | Chọn 5 | Kết thúc vòng lặp |

Các hàm nghiệp vụ không gọi `input()` hoặc `print()`. `merge_two` và `merge_all` trả về list mới, không sắp xếp hoặc sửa danh sách bưu cục.

## 2. Giải thuật trộn

### Mã giả `merge_two(left, right)`

1. Tạo `merged` rỗng, đặt hai chỉ số `i = 0`, `j = 0`, số so sánh bằng 0.
2. Khi cả hai danh sách còn phần tử: tăng bộ đếm một; so sánh giờ tại `left[i]` và `right[j]`.
3. Nếu giờ bên trái `<=` giờ bên phải, chép phần tử trái vào kết quả và tăng `i`; ngược lại chép phần tử phải và tăng `j`.
4. Khi một bên hết, nối phần còn lại của bên kia vào kết quả. Các phần tử còn lại không cần so sánh.
5. Trả về `(merged, comparisons)`.

### Mã giả `merge_all(offices)`

1. Khởi tạo kết quả rỗng và tổng so sánh bằng 0.
2. Duyệt từng bưu cục theo thứ tự trong danh sách.
3. Gọi `merge_two(kết_quả_hiện_tại, danh_sách_bưu_phẩm_của_bưu_cục)`.
4. Cập nhật kết quả và cộng số so sánh.
5. Trả về bảng kê và tổng so sánh.

### Lưu đồ dạng văn bản

```text
BẮT ĐẦU
   |
result = [], total = 0
   |
Còn bưu cục tiếp theo?
   | Có
   v
merge_two(result, danh_sách_bưu_cục)
   |
Cộng số so sánh, cập nhật result
   |
   +-------- quay lại kiểm tra bưu cục
   |
   Không
   v
Trả về (result, total)
   |
KẾT THÚC
```

## 3. Chạy tay trên dữ liệu mẫu

Dữ liệu mẫu:

- Cầu Giấy: 07:10 VP1001, 08:20 VP1003, 11:00 VP1004
- Hà Đông: 07:10 VP1002, 09:00 VP1005
- Long Biên: 08:00 VP1006, 10:00 VP1007, 11:30 VP1008

| Bước | Thao tác | Kết quả sau bước | So sánh bước này | Lũy kế |
|---|---|---|---:|---:|
| 1 | Trộn kết quả rỗng với Cầu Giấy | VP1001, VP1003, VP1004 | 0 | 0 |
| 2 | Trộn kết quả trên với Hà Đông | VP1001, VP1002, VP1003, VP1005, VP1004 | 4 | 4 |
| 3 | Trộn kết quả trên với Long Biên | VP1001, VP1002, VP1006, VP1003, VP1005, VP1007, VP1004, VP1008 | 7 | 11 |

Tổng số phép so sánh là 11. Các phần tử còn lại được nối vào sau khi một danh sách hết nên không làm tăng bộ đếm.

## 4. Vì sao dùng `<=` và trộn theo thứ tự bưu cục

Khi giờ bằng nhau, `left[i][0] <= right[j][0]` chọn phần tử bên trái trước. `merge_all` luôn trộn kết quả của các bưu cục đứng trước với bưu cục hiện tại. Vì vậy, khi hai bưu phẩm cùng giờ ở hai bưu cục khác nhau, bưu cục xuất hiện trước trong danh sách được ưu tiên. Tính chất này được giữ qua các lần trộn tiếp theo.

Không dùng `<` vì khi bằng nhau, phần tử bên phải sẽ được lấy trước, trái với quy định ưu tiên bưu cục trước.

## 5. Các trường hợp biên và thứ tự kiểm tra lỗi

- Hai bưu phẩm cùng giờ ở nhiều bưu cục: bưu cục đứng trước được đưa lên trước.
- Không có bưu cục hoặc mọi bưu cục rỗng: kết quả `[]`, 0 phép so sánh.
- Một bưu cục: `merge_two([], parcels)` tạo list mới; kết quả không phải chính list `parcels`.
- In bảng kê không làm thay đổi các list gốc.
- Khoảng giờ tính cả hai đầu; nếu không có phần tử thì in `Không có bưu phẩm trong khung giờ này`.
- Thứ tự kiểm tra khi nhận bưu phẩm: số bưu cục → định dạng mã → mã trùng → định dạng/miền giờ → giờ không sớm hơn phần tử cuối.
- Khung giờ ngược được báo `Lỗi: khung giờ ngược: Giờ bắt đầu không được muộn hơn giờ kết thúc`.

## 6. Độ phức tạp và hướng cải tiến

Gọi `k` là số bưu cục, mỗi bưu cục có khoảng `m` bưu phẩm. Cách trộn tuần tự tạo các kết quả trung gian có kích thước xấp xỉ `m, 2m, 3m, ..., km`. Tổng số phần tử được chép qua các lần trộn xấp xỉ:

`m(1 + 2 + ... + k) = m*k*(k+1)/2 = O(k²*m)`.

Với 20 bưu cục và 40.000 bưu phẩm, tổng lượng dữ liệu phải chép có thể lớn hơn cần thiết. Một hướng cải tiến là trộn theo cặp (balanced pairwise merge) để giảm số tầng trộn, hoặc dùng hàng đợi ưu tiên/min-heap để lấy phần tử nhỏ nhất từ k danh sách đã xếp. Min-heap có thể tạo bảng kê trong O(N log k), với N là tổng số bưu phẩm. Đây chỉ là hướng mô tả; phần triển khai hiện tại tuân thủ yêu cầu trộn lần lượt từng bưu cục bằng `merge_two`.
