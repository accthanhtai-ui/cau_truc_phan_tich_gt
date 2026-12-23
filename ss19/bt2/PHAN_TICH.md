# PHÂN TÍCH – BT2: Merge sort ổn định theo giá vé

## 1. Cây chia của sáu chuyến

Ký hiệu `FTxxx(giá)`:

```text
                         [FT101(250), FT108(290), FT102(310),
                          FT103(250), FT110(275), FT105(290)]
                                      /             \
              [FT101(250), FT108(290), FT102(310)]   [FT103(250), FT110(275), FT105(290)]
                       /             \                         /             \
              [FT101, FT108]       [FT102]               [FT103, FT110]     [FT105]
                 /      \                                    /      \
             [FT101]  [FT108]                              [FT103] [FT110]
```

## 2. Các lần trộn của mã Legacy (điều kiện dùng `<`)

| Lần trộn | So sánh giá | Kết quả mã cũ |
|---|---|---|
| 1 | 250 < 290 | `[FT101, FT108]` |
| 2 | Chỉ còn FT102 | `[FT101, FT108, FT102]` |
| 3 | 250 < 275 | `[FT103, FT110]` |
| 4 | Chỉ còn FT105 | `[FT103, FT110, FT105]` |
| 5 – trộn hai nửa | 250 < 250 sai, nên lấy bên phải FT103; tiếp 250 < 290 đúng, lấy FT101; tiếp 290 < 290 sai, lấy FT105; sau đó nối phần còn lại | `[FT103, FT101, FT105, FT108, FT110, FT102]` |

FT103 bị đưa lên trước FT101 ở lần trộn cuối. Phép so sánh quyết định là `key(FT101) < key(FT103)`, tức `250 < 250`, kết quả sai. Nhánh `else` lấy phần tử bên phải FT103 trước.

## 3. Tính ổn định

Một thuật toán sắp xếp ổn định khi các phần tử có khóa bằng nhau giữ nguyên thứ tự tương đối như trong đầu vào. Danh sách ban đầu theo giờ, nên FT101 (05:30) đứng trước FT103 (09:15); khi hai chuyến cùng giá, thứ tự này phải được giữ.

Tính ổn định được quyết định ngay tại bước chọn phần tử trong vòng `while` trộn: phải lấy phần tử bên trái khi hai khóa bằng nhau. Vì vậy điều kiện đúng là `key(left[i]) <= key(right[j])`, không phải `<`.

Khi mọi chuyến có giá khác nhau, không có phép so sánh khóa bằng nhau ở bước trộn. Nhánh `<` và `<=` cho cùng quyết định, nên lỗi ổn định không biểu hiện.

## 4. Xử lý k

- `ranked[:-1]` (tương đương `ranked[:k]` khi k = -1) trả mọi phần tử trừ phần tử cuối. Với kết quả đã xếp của mã Legacy, đó là `[FT103, FT101, FT105, FT108, FT110]`.
- `ranked[:0]` trả `[]`.
- Cần kiểm tra `if k <= 0: return []` trước khi sắp xếp và cắt list.

Nếu dùng `sorted(trips, key=lambda t: t[1])`, Python cũng bảo đảm sắp xếp ổn định, nên các chuyến cùng giá vẫn giữ thứ tự ban đầu theo giờ. Tuy nhiên yêu cầu bài tập không cho dùng `sorted()`.

## 5. Độ phức tạp và hướng tối ưu khi k nhỏ

Merge sort có thời gian O(n log n). Các mảng/list phụ trong quá trình trộn cần O(n) bộ nhớ phụ ở mức tổng thể. `cheapest` hiện sắp xếp toàn bộ n chuyến rồi lấy k mã, nên thời gian O(n log n), bộ nhớ phụ O(n).

Khi k rất nhỏ so với n (ví dụ k = 3), có thể dùng một cấu trúc giữ tối đa k phần tử tốt nhất (heap) hoặc duyệt một lần để duy trì k chuyến rẻ nhất. Ý tưởng này có thể giảm công việc so với sắp xếp toàn bộ danh sách; không triển khai vì đề yêu cầu dùng Merge sort.

## 6. Bốn bộ dữ liệu thử bổ sung

| Trường hợp | Dữ liệu | Kết quả mong đợi |
|---|---|---|
| k = 0 | `[('05:00',100,'A')]`, k=0 | `[]` |
| k lớn hơn số chuyến | `[('05:00',100,'A'),('06:00',200,'B')]`, k=10 | `['A','B']` |
| List rỗng | `[]`, k=3 | `[]` |
| Ba chuyến cùng giá | `[('05:00',250,'A'),('07:00',250,'B'),('09:00',250,'C')]`, k=3 | `['A','B','C']` |

Kết quả chạy thật bằng `pytest -q`: **5 passed**. Chương trình chính in đúng:

```text
Ba chuyến rẻ nhất: ['FT101', 'FT103', 'FT110']
Hai chuyến rẻ nhất: ['FT101', 'FT103']
Khách nhập -1: []
Khách nhập 10: 6 chuyến
```
