# PHÂN TÍCH – BÀI 2: BỘ ĐỐI CHIẾU GHÉP CẶP

## 1. Lỗi trong brute với bộ 2

Với `prices = [480]`, `budget = 960`, vòng ngoài chọn `i = 0`. Vòng trong cũ bắt đầu từ `j = i`, nên cũng chọn `j = 0`. Phép tính `480 + 480 = 960` đúng về tổng nhưng đã dùng cùng một phần tử hai lần. Vì vậy `brute` cũ trả `(0, 0)`, trái điều kiện `i < j`.

Dòng sai là `for j in range(i, len(prices))`. Phải bắt đầu từ `i + 1`.

Bản đối chiếu sai nguy hiểm vì có thể kết luận hàm đúng là sai hoặc hàm sai là đúng, khiến nhóm loại bỏ nhầm giải thuật.

## 2. Bộ 5 có nhiều đáp án

Với `[400, 100, 500, 200]`, ngân sách 600:

- `brute` sau khi sửa trả cặp đầu tiên `(0, 3)`.
- `find_hash` trả `(1, 2)`.
- Cả hai đều hợp lệ vì `400 + 200 = 600` và `100 + 500 = 600`.

Dòng `return result == brute(prices, budget)` trong `is_valid` cũ bắt buộc hai kết quả phải giống hệt nhau, nên báo nhầm `find_hash` sai. Cần kiểm tra tính hợp lệ thay vì so sánh hai kết quả bằng nhau.

## 3. Ba điều kiện để cặp hợp lệ

1. `0 <= i`: chỉ số không được âm. Ví dụ `(-1, 1)` sai.
2. `i < j < len(prices)`: hai vị trí phải khác nhau, đúng thứ tự và nằm trong danh sách. Ví dụ `(1, 0)`, `(0, 0)` hoặc `(0, 5)` đều sai tùy kích thước list.
3. `prices[i] + prices[j] == budget`: tổng hai giá phải đúng ngân sách. Ví dụ `[100, 200]`, ngân sách 500, cặp `(0, 1)` sai vì tổng chỉ là 300.

## 4. Trường hợp không có cặp

`is_valid` phải gọi `brute` để biết có tồn tại đáp án hay không. Nếu `brute` trả `None`, đáp án hợp lệ duy nhất là `None`. Nếu hàm cần kiểm tra trả `(0, 1)` cho list rỗng, nó bị loại vì không có chỉ số hợp lệ; kết quả không thể là cặp hai vị trí hợp lệ.

## 5. Vì sao adjacent_only qua bộ 4 và bộ 5?

- Bộ 4 có cặp đúng đứng cạnh nhau (320 và 410), nên `adjacent_only` tìm được đáp án.
- Bộ 5 có cặp đúng đứng cạnh nhau (100 và 500), nên hàm cũng tìm được đáp án.
- Bộ 6 chỉ có cặp đúng không kề nhau (100 và 400 ở vị trí 0 và 3), nên hàm bỏ sót và bị đánh dấu sai.

Nếu bỏ bộ 6, `adjacent_only` sẽ qua cả sáu bộ còn lại trong danh sách rút gọn, khiến bộ đối chiếu không phát hiện được lỗi chỉ xét phần tử kề nhau.

## 6. Hai bộ dữ liệu nên bổ sung

- Bắt thứ tự ngược: `prices = [100, 400]`, `budget = 500`; kết quả `(1, 0)` phải bị từ chối.
- Bắt ghép một phần tử với chính nó: `prices = [250]`, `budget = 500`; kết quả `(0, 0)` phải bị từ chối, đáp án đúng là `None`.

## 7. Chi phí bộ đối chiếu

Với m bộ, mỗi bộ có n giá, mỗi lần `brute` tốn `O(n²)`, nên tổng chi phí xấp xỉ `O(m × n²)` (chưa kể chi phí nhỏ của hàm được kiểm tra). Bộ đối chiếu chỉ nên dùng dữ liệu nhỏ để chạy nhanh, dễ kiểm tra kết quả và có thể vét cạn làm chuẩn.

## 8. Kết quả sau khi sửa

Với sáu bộ dữ liệu đề bài:

- `find_hash`: `[]` – đạt mọi bộ.
- `adjacent_only`: `[6]` – sai ở bộ 6.
- Hàm luôn trả `None`: sai ở các bộ có ít nhất một cặp hợp lệ, tức bộ **3, 4, 5, 6**; qua bộ 1 và 2 vì hai bộ này không có cặp hợp lệ.

Các kết quả này được kiểm tra bằng pytest đi kèm.
