# PHÂN TÍCH – BÀI 1: TRUNG BÌNH TRƯỢT

## 1. Chạy tay mã cũ với k = 3

Dữ liệu: `[40, 55, 70, 120, 90, 60, 30, 85]`.

Tổng cửa sổ đầu tiên là `40 + 55 + 70 = 165`.

| i | counts[i] | total của mã cũ sau vòng | Tổng đúng cửa sổ |
|---:|---:|---:|---:|
| 3 | 120 | 285 | 245 |
| 4 | 90 | 375 | 280 |
| 5 | 60 | 435 | 270 |
| 6 | 30 | 465 | 180 |
| 7 | 85 | 550 | 175 |

Mã cũ chỉ cộng `counts[i]` nhưng không trừ phần tử vừa ra khỏi cửa sổ. Dòng thiếu là phép trừ `counts[i-k]`, trái với bước B3. Tại `i = 3`, phải trừ `counts[0] = 40`.

## 2. Vì sao k = 8 vẫn đúng?

Khi k bằng đúng số phần tử, chỉ có một cửa sổ nên vòng lặp trượt không chạy. Tổng ban đầu đã là tổng của cả dãy. Bộ thử chỉ kiểm tra một cửa sổ không thể phát hiện lỗi cập nhật cửa sổ; cần thử k nhỏ hơn n để có nhiều lần trượt.

## 3. Trường hợp k = 9 và k = 0

- Với k = 9, mã cũ tính `sum(counts[:9])` bằng tổng cả 8 phần tử là 550, rồi vẫn tạo một cửa sổ và chia cho 9, ra khoảng 61.1. Đặc tả yêu cầu `[]` vì không đủ 9 giờ.
- Với k = 0, lỗi chia cho 0 phát sinh ở `moving_average` khi chia tổng cho k. Cần kiểm tra ngay trong `window_sums` để báo `ValueError("k phải lớn hơn 0")` trước khi tính toán.
- `[]` phù hợp hơn báo lỗi khi k dương nhưng lớn hơn số giờ: đây là trường hợp không có cửa sổ hợp lệ, không phải đầu vào k không hợp lệ.

## 4. Kết quả đúng sau khi sửa với k = 3

Sáu tổng: `165, 245, 280, 270, 180, 175`.

Sáu trung bình: `55.0, 81.7, 93.3, 90.0, 60.0, 58.3`.

Trung bình cao nhất là khoảng **93.3 lượt**, ở cửa sổ giờ thứ **3, 4, 5** (các giá trị 70, 120, 90).

## 5. So sánh chi phí với 200.000 giờ, k = 50.000

Có `200.000 - 50.000 + 1 = 150.001` cửa sổ.

- Tính lại từ đầu: khoảng `150.001 × 50.000 = 7.500.050.000` lượt cộng (xấp xỉ), độ phức tạp `O(nk)`.
- Cửa sổ trượt: tính tổng đầu khoảng 49.999 phép cộng; sau đó mỗi lần trượt cộng một giá trị mới và trừ một giá trị cũ, khoảng 150.000 lần cập nhật với 2 phép toán mỗi lần. Tổng cỡ 350.000 phép toán số học, độ phức tạp `O(n)`.

## 6. Năm bộ dữ liệu biên

| Bộ thử | Dữ liệu | Kỳ vọng |
|---|---|---|
| k = 1 | `[4, 7, 2]` | `[4, 7, 2]` |
| k = n | `[4, 7, 2]`, k = 3 | `[13]` |
| k = n + 1 | `[4, 7, 2]`, k = 4 | `[]` |
| Dãy rỗng | `[]`, k = 1 | `[]` |
| k = 0 | `[4, 7, 2]`, k = 0 | `ValueError("k phải lớn hơn 0")` |

Các kết quả trên được kiểm tra trong bộ pytest đi kèm.
