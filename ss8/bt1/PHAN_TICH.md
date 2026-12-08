# PHÂN TÍCH BÀI 1

## 1. Phân tích lỗi

1. Sau lần gọi đầu, `size` tăng do lệnh `playlist.add_first(code)`. Trước đó node cũ chỉ được nối bỏ khỏi danh sách nhưng chưa giảm `size`. Cần thêm `playlist.size -= 1` ngay sau khi gỡ node thành công và trước khi gọi `add_first`.

2. Khi tìm thấy `ZM004` ở cuối, lệnh `prev.next = prev.next.next` làm `tail` vẫn trỏ tới node `ZM004` vừa bị tách ra. Cần cập nhật `playlist.tail = prev` trong nhánh tìm thấy node, khi node đó chính là `tail`.

3. Vòng `while` bắt đầu kiểm tra từ `prev.next`, nên không xét `head`. Khi `ZM004` đã ở đầu, vòng lặp không tìm thấy nó nhưng chương trình vẫn gọi `add_first`, tạo thêm một node `ZM004` mới. Vì vậy danh sách bị trùng.

4. Với `ZM999`, vòng lặp đi tới cuối danh sách rồi kết thúc khi `prev.next is None`. Mã cũ không phân biệt tìm thấy và không tìm thấy, vẫn chạy `add_first(code)` rồi trả về `True`, nên `ZM999` bị thêm vào dù không tồn tại.

5. Do `tail` không được cập nhật khi gỡ node cuối, `tail` vẫn trỏ tới node cũ đã bị tách. Lần `add_last("ZM005")` nối bài mới vào node cũ đó thay vì cuối danh sách đang được duyệt từ `head`, nên `ZM005` không xuất hiện khi duyệt.

6. Danh sách rỗng có `head = None`. Lệnh `prev = playlist.head` khiến `prev` là `None`, sau đó truy cập `prev.next` gây `AttributeError`.

7. Các trường hợp cần kiểm tra trước khi gỡ:
   - Danh sách rỗng: trả về `False`.
   - Mã bài nằm ở `head`: không cần thay đổi, trả về `True`.
   - Mã bài không tồn tại: giữ nguyên danh sách, trả về `False`.
   - Tìm thấy bài ở vị trí khác: gỡ node, cập nhật `tail` nếu cần, giảm `size`, đưa bài lên đầu và trả về `True`.

8. Độ phức tạp thời gian là `O(n)` vì trong trường hợp xấu nhất phải duyệt lần lượt các node để tìm mã bài. Vòng `while` tìm kiếm quyết định chi phí này; các thao tác nối node và cập nhật con trỏ chỉ tốn `O(1)`.

## 2. Hàm đã sửa

Hàm kiểm tra danh sách rỗng và trường hợp bài đã ở đầu trước. Khi tìm thấy bài, hàm nối lại liên kết, cập nhật `tail` nếu đó là node cuối, giảm `size` rồi mới thêm bài lên đầu. Nếu duyệt hết mà không thấy mã bài thì trả về `False`.
