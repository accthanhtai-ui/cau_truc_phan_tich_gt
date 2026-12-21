# PHÂN TÍCH – BÀI TẬP 2: PHÒNG ĐO THUẬT TOÁN SẮP XẾP

## 1. Input / Output và bẫy của bốn hàm

### `make_data(kind, n, seed=15)`

- Input: tên một trong bốn loại dữ liệu, số phần tử `n >= 0`, và seed.
- Output: list gồm n số nguyên khác nhau. Cùng `kind`, `n`, `seed` luôn tạo cùng kết quả.
- `xáo trộn`: trả về mẫu ngẫu nhiên có thứ tự ban đầu.
- `đã xếp`: mẫu trên được sắp tăng dần bằng vòng lặp chèn.
- `xếp ngược`: đảo thứ tự của mẫu đã xếp.
- `gần xếp xong`: bắt đầu từ mẫu đã xếp, dùng `Random(seed + 1)` đổi chỗ năm cặp kề nhau; nếu n < 2 thì giữ nguyên.
- Tên loại khác phải báo `ValueError` đúng thông báo. Không gọi `sort()` hoặc `sorted()`.

### `count(algorithm, data)`

- Input: thuật toán `selection`, `bubble`, `insertion` và list dữ liệu.
- Output: số lần so sánh hai phần tử trong lúc sắp xếp.
- Dữ liệu được sao chép trước khi sắp xếp nên list gốc không thay đổi.
- Bubble có cờ dừng sớm.
- Insertion tính cả lần so sánh cuối cùng làm vòng dịch dừng; nếu đã đi hết bên trái thì không có phép so sánh với chỉ số âm.
- Tên thuật toán không hợp lệ phải báo `ValueError` đúng thông báo.

### `growth(algorithm, kind, n)`

- Input: thuật toán, loại dữ liệu và n.
- Output: số so sánh ở n và 2n, kèm tỉ lệ `2n / n` làm tròn hai chữ số.
- Với `n < 2`, trả về `Không đủ dữ liệu` để tránh trường hợp dữ liệu quá nhỏ hoặc chia cho 0.

### `recommend(n)`

- Input: kích thước n.
- Output: bốn dòng theo thứ tự xáo trộn, gần xếp xong, đã xếp, xếp ngược.
- Mỗi dòng in số so sánh của Selection / Bubble / Insertion và thuật toán có số so sánh nhỏ nhất.
- Nếu hòa, nối tên bằng `hoặc` theo đúng thứ tự Selection, Bubble, Insertion; nếu cả ba bằng nhau thì ghi `như nhau`.

## 2. Quy trình đo sáu bước (Lesson 04)

1. **B1 – Chọn phép toán cần đếm:** chỉ đếm phép so sánh hai phần tử trong mảng.
2. **B2 – Chọn thuật toán:** Selection, Bubble có dừng sớm, hoặc Insertion.
3. **B3 – Chọn dữ liệu:** `make_data` tạo bốn loại đầu vào có thể tái lập.
4. **B4 – Thực hiện và đếm:** `count` chạy thuật toán trên bản sao và tăng bộ đếm ngay tại dòng so sánh.
5. **B5 – So sánh quy mô:** `growth` đo ở n và 2n; `recommend` so ba thuật toán trên đủ bốn loại dữ liệu.
6. **B6 – Kết luận:** chọn thuật toán theo dạng dữ liệu và số đo, không chỉ dựa vào cảm giác hoặc một trường hợp.

## 3. Vì sao dùng `random.Random(seed)` và bản sao?

- `random.Random(seed)` tạo bộ sinh ngẫu nhiên riêng. Nó không phụ thuộc trạng thái ngẫu nhiên toàn cục của chương trình, vì vậy kết quả lặp lại được và không bị ảnh hưởng bởi nơi khác gọi `random`.
- `count` phải dùng `data[:]` vì list đầu vào có thể là dữ liệu thật đang được màn hình khác sử dụng. Nếu sắp xếp trực tiếp, phép đo sẽ làm thay đổi thứ tự dữ liệu; các thuật toán tiếp theo cũng không còn được đo trên cùng đầu vào.

## 4. Chạy tay `count` trên `[13, 10, 14]`

### Selection sort

- So sánh 10 với 13: nhỏ hơn, cập nhật vị trí nhỏ nhất.
- So sánh 14 với 10: không nhỏ hơn.
- So sánh 14 với 13 ở lượt kế tiếp: không nhỏ hơn.
- Tổng: **3** phép so sánh.

### Bubble sort (dừng sớm)

- So sánh 13 với 10: đổi chỗ, mảng thành `[10, 13, 14]`.
- So sánh 13 với 14: không đổi chỗ.
- Lượt tiếp theo so sánh 10 với 13: không đổi chỗ; không có đổi chỗ trong lượt nên dừng sớm.
- Tổng: **3** phép so sánh.

### Insertion sort

- Chèn 10 vào phần đã xếp `[13]`: so sánh 13 > 10, dịch 13 sang phải. Đã hết phần bên trái nên dừng.
- Chèn 14: so sánh 13 > 14 là sai, vòng dịch dừng.
- Tổng: **2** phép so sánh.

## 5. Đọc kết quả `recommend(100)` và `growth`

Kết quả `recommend(100)`:

| Dữ liệu | Selection | Bubble | Insertion | Kết luận |
|---|---:|---:|---:|---|
| Xáo trộn | 4950 | 4830 | 2388 | Insertion |
| Gần xếp xong | 4950 | 294 | 104 | Insertion |
| Đã xếp | 4950 | 99 | 99 | Bubble hoặc Insertion |
| Xếp ngược | 4950 | 4950 | 4950 | Như nhau |

- Với dữ liệu xáo trộn, Insertion có số so sánh thấp nhất trong lần đo này.
- Với dữ liệu gần xếp xong, Insertion tận dụng được thứ tự có sẵn nên nổi bật.
- Với dữ liệu đã xếp, Bubble và Insertion chỉ cần n−1 phép so sánh.
- Với dữ liệu xếp ngược, cả ba đều có 4950 phép so sánh ở n = 100.

Hai phép đo tăng trưởng:

- `Insertion, gần xếp xong: 104 -> 204 (×1.96)`: khi n tăng gấp đôi, số so sánh gần gấp đôi, thể hiện xu hướng O(n) trên dữ liệu gần xếp xong.
- `Selection, đã xếp: 4950 -> 19900 (×4.02)`: khi n tăng gấp đôi, số so sánh gần gấp bốn, phù hợp xu hướng O(n²). Selection vẫn quét toàn bộ phần chưa xét dù dữ liệu đã có thứ tự.

## 6. Bộ dữ liệu kiểm thử

| # | Đầu vào / bẫy | Kết quả mong đợi | Kết quả chạy thật |
|---:|---|---|---|
| 1 | `make_data("xáo trộn", 5)` gọi hai lần | Hai list giống nhau | Đạt |
| 2 | `count("bubble", [988, 213, 11, 533, 753])` | `9`, list gốc giữ nguyên | `9`, list gốc giữ nguyên |
| 3 | `count("heap", [3, 1, 2])` | `ValueError: Thuật toán không hợp lệ: heap` | Đúng thông báo |
| 4 | `make_data("ngẫu nhiên", 5)` | `ValueError: Loại dữ liệu không hợp lệ: ngẫu nhiên` | Đúng thông báo |
| 5 | Dữ liệu đã xếp / xếp ngược, n = 100 | Bubble = Insertion = 99; cả ba xếp ngược = 4950 | Đúng |
| 6 | List rỗng, list một phần tử; `growth(..., 1)` | 0 phép so sánh; `Không đủ dữ liệu` | Đúng |

## 7. Độ phức tạp thời gian

Gọi n là số phần tử:

| Hàm / thuật toán | Tốt nhất | Xấu nhất | Giải thích |
|---|---|---|---|
| `count("selection")` | O(n²) | O(n²) | Luôn so sánh n(n−1)/2 cặp |
| `count("bubble")` | O(n) | O(n²) | Đã xếp thì một lượt n−1 so sánh rồi dừng; xấu nhất nhiều lượt |
| `count("insertion")` | O(n) | O(n²) | Đã xếp thì mỗi phần tử chỉ so một lần; ngược thứ tự phải dịch nhiều phần tử |
| `recommend(n)` | O(n²) | O(n²) | Đo ba thuật toán trên bốn loại dữ liệu; Selection luôn O(n²), chi phối tổng |

`make_data` có chi phí tạo mẫu O(n) kỳ vọng; các bước tự sắp xếp dữ liệu có thể tốn O(n²). Bảng trên tập trung vào hàm đo `count` và tổng chi phí của `recommend`.
