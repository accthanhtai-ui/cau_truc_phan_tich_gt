# PHÂN TÍCH – BÀI TẬP 1: INSERTION SORT

## 1. Phân tích mã cũ

### Thêm 89 vào `[49, 79, 99, 99, 149]`

Sau `append(89)`, danh sách là `[49, 79, 99, 99, 149, 89]`, `j = 4`.

| Lượt | j | So sánh | Kết quả |
|---|---:|---|---|
| 1 | 4 | `149 >= 89` đúng | Dịch 149 từ ô 4 sang ô 5 |
| 2 | 3 | `99 >= 89` đúng | Dịch 99 từ ô 3 sang ô 4 |
| 3 | 2 | `99 >= 89` đúng | Dịch 99 từ ô 2 sang ô 3 |
| 4 | 1 | `79 >= 89` sai | Dừng |

Mã cũ đặt 89 vào `j + 1 = 2`, đúng vị trí trong trường hợp này, nhưng `return j` trả về 1 nên vị trí tô sáng bị lệch một ô.

### Thêm 29

Sau khi thêm tạm cuối, `j = 4`. Mã cũ dịch 149, 99, 99, 79. Khi `j` giảm về 0, điều kiện `j > 0` sai nên vòng lặp dừng mà chưa xét 49 ở ô 0. Sau đó đặt 29 vào `j + 1 = 1`, tạo `[49, 29, 79, 99, 99, 149]`, làm mất thứ tự tăng dần.

### Thêm 99 khi đã có hai món 99

Mã cũ dùng điều kiện `board[j] >= price`, nên nó dịch cả phần tử bằng 99. Món 99 mới bị đặt trước các món 99 cũ (vị trí 2 trong trạng thái sau khi đã thêm 89). Đề yêu cầu món mới đứng sau các món bằng giá, nên chỉ được dịch phần tử lớn hơn: dùng `>` thay cho `>=`.

### Vị trí trả về và bảng rỗng

Dòng `return j` sai vì ô chèn thực tế là `j + 1`. Với bảng rỗng, sau `append`, `j = -1`; không vào vòng lặp, đặt giá ở ô `j + 1 = 0` nhưng trả về `-1`.

## 2. Tổng hợp lỗi và dữ liệu nhỏ nhất làm lộ lỗi

Có **3 lỗi logic**:

1. `while j > 0`: không xét ô 0. Dữ liệu nhỏ nhất làm lộ: `board = [1]`, thêm `0`.
2. `board[j] >= price`: đẩy món cùng giá sang phải, khiến món mới đứng trước món cũ. Dữ liệu nhỏ nhất: `board = [1]`, thêm `1`.
3. `return j`: trả về chỉ số trước ô chèn; bảng rỗng cũng trả `-1`. Dữ liệu nhỏ nhất: `board = []`, thêm `1`.

## 3. Số phép so sánh sau khi sửa

Với bảng có n phần tử, số phép so sánh giữa giá mới và phần tử đang xét:

- Ít nhất: **1** phép so sánh khi bảng không rỗng và giá mới lớn hơn hoặc bằng phần tử cuối; vòng lặp kiểm tra một lần rồi dừng.
- Nhiều nhất: **n** phép so sánh khi giá mới nhỏ hơn mọi phần tử; thuật toán xét từ ô `n-1` đến ô `0`.
- Với bảng rỗng: **0** phép so sánh vì không có phần tử nào để xét.

## 4. Lợi ích so với sắp xếp lại toàn bộ

Chèn một món vào bảng đã xếp sẵn chỉ cần tối đa n phép so sánh và tối đa n lần dịch. Nếu thêm cuối rồi chạy lại Insertion sort trên toàn bộ n+1 phần tử, hệ thống phải duyệt lại nhiều phần tử đã có; trong trường hợp xấu có thể tốn bậc O(n²). Chèn một lượt phù hợp hơn vì tận dụng thứ tự sẵn có, có chi phí O(n) xấu nhất và O(1) tốt nhất về số so sánh (với bảng không rỗng).

## 5. Bộ dữ liệu kiểm thử và kết quả chạy

| Trường hợp | Bảng ban đầu | Giá thêm | Vị trí mong đợi | Bảng sau chèn |
|---|---|---:|---:|---|
| Bảng trống | `[]` | 59 | 0 | `[59]` |
| Giá rẻ nhất | `[49, 79, 99]` | 29 | 0 | `[29, 49, 79, 99]` |
| Giá đắt nhất | `[29, 49, 79]` | 199 | 3 | `[29, 49, 79, 199]` |
| Giá trùng | `[49, 79, 99, 99, 149]` | 99 | 4 | `[49, 79, 99, 99, 99, 149]` |
| Giá ở giữa | `[49, 79, 99, 149]` | 89 | 2 | `[49, 79, 89, 99, 149]` |

Kết quả chạy thật của năm trường hợp trên trùng với vị trí và bảng mong đợi.

## 6. Mã sau khi sửa

- Điều kiện `j >= 0` cho phép xét cả ô 0.
- Điều kiện `board[j] > price` chỉ dịch món đắt hơn, giữ thứ tự trước-sau của các món cùng giá.
- `return j + 1` trả về đúng ô vừa đặt giá mới.
