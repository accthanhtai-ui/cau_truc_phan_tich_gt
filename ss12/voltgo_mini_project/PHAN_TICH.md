# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Hồ Thanh Tài
- **Lớp:** IT301
- **Link repository:** https://github.com/thanhtai/IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel Core i5 / Windows 11, Python 3.11

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`) | `enqueue` O(1), `dequeue` O(1) | Thêm cuối và lấy đầu đều đạt O(1) tuyệt đối, đúng nguyên tắc FIFO của hàng chờ trạm sạc. | `list` của Python vì `pop(0)` mất O(n) do phải dời toàn bộ phần tử phía sau. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` kết hợp biến đếm `_lien_tiep` | `dequeue` O(1), kiểm tra đếm O(1) | Tách riêng hai mức ưu tiên giúp điều phối tỷ lệ 3:1 tức thì mà không cần sắp xếp lại. | Một hàng đợi duy nhất vì phải duyệt tìm xe ưu tiên hoặc chèn giữa gây tốn O(n). |
| Xe rời hàng chờ (FR-07) | Duyệt tuyến tính trên `LinkedQueue` (`roi_hang`) | Tìm kiếm và ngắt nối con trỏ O(n) | Hàng chờ thực tế tại trạm sạc ít phần tử, ngắt con trỏ trực tiếp giữ nguyên thứ tự các xe còn lại. | Bảng băm (`dict`/`set`) vì vi phạm ràng buộc C-03 và không giữ thứ tự FIFO. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` kết hợp hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push` O(1), `pop` O(1), `clear` O(1) | Thao tác gần nhất luôn được hoàn tác trước (LIFO), xóa lịch sử làm lại chỉ mất O(1) bằng cách đặt `head = None`. | Lưu toàn bộ bản sao danh sách mỗi bước vì tốn bộ nhớ O(n) cho mỗi lần thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1), tự đẩy phần tử cũ nhất O(1) | Tự động giới hạn tối đa 5 phần tử gần nhất theo thứ tự cũ trước mới sau mà không cần cắt mảng thủ công. | `list` thông thường vì `pop(0)` khi vượt quá 5 phần tử tốn O(n) dịch chuyển. |
| Tính tiền theo bậc (FR-08) | Danh sách tuple `BANG_GIA` kết hợp đệ quy | Đệ quy qua $k$ bậc giá O(k) | Bảng giá chỉ có vài bậc cố định nên đệ quy rất gọn, dễ mở rộng khi thêm bậc mới mà không dùng vòng lặp. | Chuỗi `if/elif` cứng nhắc vì không xử lý được bảng giá tùy biến truyền vào tham số. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo Node mới và cập nhật trực tiếp con trỏ `tail.next` cùng `tail`. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị tại `head` và dời con trỏ `head` sang `head.next`. |
| LinkedQueue.roi_hang | O(n) | Trong trường hợp xấu nhất phải duyệt qua toàn bộ $n$ Node để tìm biển số ở cuối hàng hoặc không tồn tại. |
| LichSac.huy_lich | O(n) | Cần tìm vị trí (`index`) và xóa phần tử (`pop(vi_tri)`) trên `list` nên phải dịch chuyển tối đa $n$ phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Khi hoàn tác thao tác hủy, phương thức `list.insert(vi_tri, bien_so)` phải dời tối đa $n$ phần tử về sau. |
| TramSac.xe_den | O(n) | Phải duyệt qua cả hai hàng chờ ưu tiên và thường để kiểm tra biển số xe đã tồn tại hay chưa. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra biến đếm `_lien_tiep`, gọi `dequeue()` từ một trong hai hàng đợi và `append` vào `deque`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 45.1 | 21.6 | 1.3
40000 | 167.0 | 43.7 | 2.7
80000 | 818.6 | 86.7 | 5.8
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi $n$ tăng gấp đôi (từ 20.000 lên 40.000 và 80.000), thời gian chạy của `list.pop(0)` tăng khoảng 3,7 đến 4,9 lần (xấp xỉ $2^2 = 4$ lần) do độ phức tạp tổng cộng khi lấy hết $n$ phần tử là $O(n^2)$ vì mỗi lần xóa đầu mảng phải dịch chuyển toàn bộ phần tử còn lại. Trong khi đó, thời gian của `LinkedQueue` và `deque` chỉ tăng khoảng 2 lần khi $n$ gấp đôi, chứng tỏ tổng thời gian lấy hết $n$ phần tử là tuyến tính $O(n)$ (mỗi thao tác lấy đầu mất $O(1)$). `deque` nhanh hơn `LinkedQueue` khoảng 15 lần do được cài đặt bằng mã C tối ưu bộ nhớ đệm của Python, nhưng `LinkedQueue` vẫn hoàn toàn đáp ứng chuẩn hiệu năng $O(1)$ cho bài toán điều phối trạm sạc VoltGo.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua danh sách `ds_phien` một lần duy nhất và cộng dồn trường `kwh`, trả về 0 khi danh sách rỗng. |
| ai_bo_phien_xong | Sai | O(n²) | Vừa lặp `for` vừa gọi `ds_phien.remove(phien)` làm thay đổi trực tiếp danh sách đầu vào (sai yêu cầu) và bỏ sót phần tử liền kề khi có 2 phiên `"xong"` đứng cạnh nhau. |
| ai_dem_luot | Đúng logic, kém hiệu năng | O(n²) | Trả về đúng kết quả và giữ thứ tự xuất hiện đầu tiên, nhưng dùng `bs not in [cap[0] ...]` và `ds_bien_so.count(bs)` bên trong vòng lặp khiến độ phức tạp lên tới $O(n^2)$. |
