# PHÂN TÍCH – ĐỀ 2: JOLLIBEE KITCHEN DISPLAY CLI

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem màn hình | Không có | Danh sách mã/món và số đơn hiện tại trên 6 |
| Thêm đơn | Tên món | Tạo mã tiếp theo; nếu đủ 6 đơn thì báo mã cũ nhất rời màn hình |
| Làm xong đơn | Mã đơn | Xóa đúng đơn nếu tìm thấy; mã không phân biệt hoa/thường |
| Đo | Không có (20.000 phần tử; N = 1.000, 2.000, 4.000) | Bảng thời gian thực tế của ba phương pháp |
| Thoát | Lựa chọn 5 | Kết thúc vòng lặp |

Tên món rỗng hoặc dài hơn 100 ký tự bị từ chối. Mã không có trên màn hình được báo không tìm thấy. Menu sai không làm dừng chương trình.

## 2. Luồng chương trình

1. Tạo `Board` bằng `make_board()`, trong đó `orders` là `deque(maxlen=6)`.
2. Hiện menu và xử lý lựa chọn trong vòng lặp.
3. Khi thêm, kiểm tra tên món; lấy đơn đầu tiên nếu deque đã đầy, tạo mã mới rồi append. `deque(maxlen=6)` tự loại phần tử cũ nhất.
4. Khi hoàn thành, tìm mã không phân biệt hoa/thường rồi dùng `remove` để bỏ đơn tương ứng.
5. Khi đo, lần lượt chạy ba hàm với cùng dãy 20.000 phần tử và từng giá trị N; dùng `perf_counter` để đo mili giây.

## 3. Độ phức tạp

Gọi N là giới hạn cần giữ và m là tổng số phần tử thêm:
- `del items[0]`: mỗi lần vượt N cần dịch chuyển các phần tử còn lại, `O(N)`; tổng `O(mN)` khi luôn đầy.
- Cắt lát `items = items[-N:]`: mỗi lần cắt phải tạo list mới và sao chép tối đa N phần tử, `O(N)`; tổng `O(mN)` khi luôn đầy.
- `deque(maxlen=N)`: append ở hai đầu có chi phí `O(1)`; tổng `O(m)`. Deque tự loại phần tử cũ khi đầy.

Bảng đo thời gian phụ thuộc máy và tải hệ thống. Chạy `python main.py`, chọn chức năng 4 để lấy số đo thực tế trên máy đang chạy; không nên chép số minh họa của đề thành kết quả đo của máy mình.

## 4. Phân tích bẫy và quyết định thiết kế

- Chỉ báo đơn rời màn hình khi deque đã đủ 6 phần tử trước khi thêm; đơn bị đẩy ra là đơn ở đầu deque.
- Nếu bếp làm xong một đơn trước, deque còn chỗ; lần thêm sau không loại đơn nào.
- Khi số phần tử ít hơn N, cả ba cách giữ nguyên tất cả phần tử theo thứ tự ban đầu.
- `finish_order` dùng `remove` để xóa đúng đơn theo mã. Với màn hình chỉ có 6 đơn, tối đa phải tìm/xóa 6 phần tử nên chi phí nhỏ, xem như hằng số trong nghiệp vụ này. Nếu N = 100.000, tìm và xóa giữa deque có thể phải duyệt và dịch chuyển nhiều phần tử, `O(N)`; khi đó nên cân nhắc cấu trúc dữ liệu khác nếu cần xóa tùy ý thường xuyên.
- Với màn hình bếp Jollibee chỉ hiển thị 6 đơn gần nhất, `deque(maxlen=6)` phù hợp vì thêm cuối và tự loại đầu hiệu quả, code ngắn và đúng nghiệp vụ.

## 5. Bảng đo trên máy

Chạy `python main.py` → chọn `4`. Chương trình tự đo 20.000 lần thêm cho N = 1.000, 2.000, 4.000 và in bảng theo mẫu. Thời gian thay đổi theo CPU, phiên bản Python và tải máy; ghi lại kết quả xuất hiện trên máy của bạn vào bảng dưới.

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---:|---:|---:|---:|
| 1000 | ghi kết quả chạy | ghi kết quả chạy | ghi kết quả chạy |
| 2000 | ghi kết quả chạy | ghi kết quả chạy | ghi kết quả chạy |
| 4000 | ghi kết quả chạy | ghi kết quả chạy | ghi kết quả chạy |

Khi N tăng gấp đôi, hai cách dùng list thường tăng thời gian do phải dịch chuyển/sao chép nhiều phần tử hơn; deque gần như không phụ thuộc N trong thao tác append. Số lần tăng cụ thể cần dựa trên kết quả đo thực tế.
