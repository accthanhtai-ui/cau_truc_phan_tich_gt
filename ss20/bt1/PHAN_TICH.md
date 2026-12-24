# PHÂN TÍCH – BT1: CGV Showtimes CLI

## 1. Dữ liệu và thiết kế hàm

Mỗi suất chiếu là một list gồm `[mã, phim, giờ, phòng, ghế_trống]`. Mã suất được so sánh không phân biệt hoa thường.

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem lịch | Tiêu chí 1, 2 hoặc 3 | In danh sách đã sắp xếp; danh sách gốc không đổi |
| Đặt vé | Mã suất, số vé nguyên | Trừ số ghế và in số ghế còn lại; sai mã, hết vé hoặc số vé không hợp lệ thì báo lỗi |
| Suất còn vé | Không có | In các suất có ghế trống lớn hơn 0, theo giờ rồi phòng |
| Thoát | Chọn 4 | Kết thúc vòng lặp |

`sort_shows` và `available_shows` chỉ trả dữ liệu, không gọi `input()` hoặc `print()`. `book_ticket` trả về cặp `(thành_công, thông_báo)` và chỉ thay đổi số ghế của suất được đặt.

## 2. Khóa tuple và thứ tự sắp xếp

Python so sánh tuple theo thứ tự từ trái sang phải. Phần tử đầu tiên khác nhau quyết định kết quả; chỉ khi bằng nhau mới xét phần tử kế tiếp.

- Tiêu chí 1: `(giờ, phòng)` – cả hai tăng dần.
- Tiêu chí 2: `(-ghế_trống, giờ, phòng)` – số ghế giảm dần nhờ đổi dấu, giờ và phòng tăng dần.
- Tiêu chí 3: `(tên_phim.casefold(), giờ)` – tên phim A-Z không phân biệt hoa thường, sau đó giờ tăng dần.

### Chạy tay tiêu chí 2

| Mã | Ghế | Giờ | Phòng | Khóa |
|---|---:|---|---|---|
| S01 | 42 | 19:30 | P3 | `(-42, "19:30", "P3")` |
| S02 | 120 | 09:15 | P1 | `(-120, "09:15", "P1")` |
| S03 | 42 | 09:15 | P2 | `(-42, "09:15", "P2")` |
| S04 | 0 | 21:50 | P1 | `(0, "21:50", "P1")` |
| S05 | 80 | 14:00 | P2 | `(-80, "14:00", "P2")` |
| S06 | 42 | 19:30 | P1 | `(-42, "19:30", "P1")` |

Thứ tự khóa tăng dần: S02, S05, S03, S06, S01, S04. Nhóm 42 ghế được xếp theo giờ tăng dần; cùng 19:30 thì P1 trước P3.

### Vì sao `reverse=True` sai

Nếu dùng `(ghế_trống, giờ, phòng)` cùng `reverse=True`, toàn bộ tuple bị đảo chiều. Nhóm 42 ghế sẽ thành S01 (19:30, P3), S06 (19:30, P1), S03 (09:15, P2): giờ muộn đứng trước giờ sớm và phòng P3 đứng trước P1. Cách đúng là dùng `(-ghế_trống, giờ, phòng)` và không dùng `reverse=True`.

## 3. Bất biến và các trường hợp biên

- Hai suất cùng giờ: phòng nhỏ hơn đứng trước.
- Hai suất cùng ghế trống: giờ sớm đứng trước, sau đó phòng tăng dần.
- Mọi lần xem lịch đều tạo list mới, không thay đổi thứ tự `shows` gốc.
- Suất 0 ghế báo `Suất <mã> đã hết vé`; suất này không xuất hiện trong danh sách còn vé.
- Đặt 0 vé, số âm hoặc nhiều hơn số ghế còn lại đều bị từ chối.
- Mã suất nhập khác hoa thường vẫn tìm đúng suất.
- Tiêu chí không thuộc 1, 2, 3 báo đúng `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`.
- Với dữ liệu lớn, mỗi lần sắp xếp dùng đúng một lần `sorted` với khóa tuple.

## 4. Luồng chương trình (mã giả)

1. Tạo dữ liệu bằng `make_shows()`.
2. In menu và nhận lựa chọn.
3. Nếu chọn 1: in menu tiêu chí, chuyển lựa chọn thành số, gọi `sort_shows`, in kết quả; lỗi tiêu chí thì báo lỗi và quay lại menu.
4. Nếu chọn 2: nhận mã và số vé, gọi `book_ticket`, in thông báo trả về.
5. Nếu chọn 3: gọi `available_shows` và in kết quả.
6. Nếu chọn 4: kết thúc; lựa chọn khác báo lỗi rồi tiếp tục.

## 5. Độ phức tạp

`sort_shows` có độ phức tạp thời gian O(n log n) trong trường hợp trung bình và xấu theo mô hình sắp xếp so sánh của Python; bộ nhớ phụ O(n) cho list kết quả. Với 20.000 suất, một lần `sorted` có chi phí phù hợp và không cần tự viết vòng lặp sắp xếp.

`sorted(iterable, key=...)` tạo và trả về một list mới, giữ nguyên iterable ban đầu. `list.sort()` sắp xếp trực tiếp list tại chỗ và trả về `None`; vì vậy gán `shows = shows.sort()` sẽ làm `shows` thành `None` và cũng phá vỡ yêu cầu giữ lịch gốc.
