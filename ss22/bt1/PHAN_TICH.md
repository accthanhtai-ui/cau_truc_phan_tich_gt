# PHÂN TÍCH – BT1: NGUYỄN KIM PRICE FILTER CLI

## 1. Dữ liệu và quy tắc sắp xếp

Mỗi sản phẩm là bộ `(giá, mã, tên)`. Danh mục tăng dần theo thứ tự từ điển của tuple: ưu tiên giá, sau đó mã, rồi tên. `make_catalog()` tạo đúng 8 sản phẩm mẫu trong đề.

`check_price` nhận số nguyên hoặc chuỗi số có dấu chấm phân cách hàng nghìn, ví dụ `3990000` và `3.990.000`. Giá hợp lệ nằm trong `[0, 200000000]`.

## 2. Input/Output và luồng chức năng

| Chức năng | Input | Output / xử lý lỗi |
|---|---|---|
| 1. Xem danh mục | Không | In từng sản phẩm theo thứ tự và `Có n sản phẩm`. Danh mục rỗng in `Có 0 sản phẩm`. |
| 2. Lọc theo giá | Cách lọc 1–4; giá hoặc hai đầu khoảng | In danh sách kết quả và số lượng. Giá sai báo `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`. |
| 2.1 Trong khoảng | `từ`, `đến` | Lọc đóng `[từ, đến]`, gồm cả hai đầu. Nếu `từ > đến`, báo `Lỗi: Khoảng giá không hợp lệ: ...`. Khoảng rỗng in `Có 0 sản phẩm`. |
| 2.2 Dưới mức | Một mức giá | Chỉ lấy giá nhỏ hơn mức đó; sản phẩm bằng mức bị loại. |
| 2.3 Từ mức trở lên | Một mức giá | Lấy giá lớn hơn hoặc bằng mức đó. |
| 2.4 Quay lại | `4` | Trở về menu chính. Lựa chọn ngoài 1–4 báo lỗi và tiếp tục. |
| 3. Gợi ý ngân sách | Ngân sách | In sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách. Không tồn tại thì in `không có`. |
| 4. Thêm sản phẩm | Giá, mã NK + 4 chữ số, tên 1–40 ký tự | Chèn sau các sản phẩm cùng giá; in `Đã thêm <mã> ở vị trí <i>`. Dữ liệu sai không làm thay đổi danh mục. |
| 5. Thoát | `5` | Kết thúc chương trình. |

Luồng tổng quát: tạo danh mục → in menu → đọc lựa chọn → gọi hàm nghiệp vụ tương ứng → bắt `ValueError` và in sau tiền tố `Lỗi:` → quay lại menu. Hàm nghiệp vụ không đọc/ghi màn hình.

## 3. Mốc tìm kiếm bisect

Vì tuple được so sánh từ trái sang phải, `(giá,)` ngắn hơn và là tiền tố của mọi tuple sản phẩm có cùng giá. Do đó `(3.990.000,)` đứng trước cả `(3.990.000, "NK1002", ...)` và `(3.990.000, "NK1005", ...)`.

Với danh mục mẫu, chỉ số bắt đầu từ 0:

| Mốc | `bisect_left(catalog, (mốc,))` | Ý nghĩa |
|---:|---:|---|
| 3.990.000 | 1 | Trước sản phẩm đầu tiên giá 3.990.000 |
| 4.000.000 | 3 | Trước sản phẩm đầu tiên giá từ 4.000.000 |
| 8.990.000 | 4 | Trước sản phẩm đầu tiên giá 8.990.000 |
| 9.000.000 | 6 | Trước sản phẩm đầu tiên giá từ 9.000.000 |

- Khoảng đóng `[a, b]`: `start = bisect_left(catalog, (a,))`, `end = bisect_left(catalog, (b + 1,))`; kết quả `catalog[start:end]`.
- Dưới `p`: `catalog[:bisect_left(catalog, (p,))]`.
- Từ `p` trở lên: `catalog[bisect_left(catalog, (p,)):]`.
- Ngân sách `p`: `bisect_left(catalog, (p + 1,))` đặt sau toàn bộ sản phẩm giá không quá `p`; phần tử ngay trước là lựa chọn vừa túi tiền nhất, phần tử tại vị trí đó là rẻ nhất vượt ngân sách.

### Vì sao dùng `giá đến + 1`?

Giá là số nguyên. Mọi giá từ `a` đến `b`, kể cả `b`, đều nhỏ hơn `b + 1`. Vì vậy `bisect_left((b + 1,))` là điểm kết thúc lát cắt chính xác.

Nếu dùng `bisect_right(catalog, (b,))`, tuple mốc `(b,)` vẫn đứng trước các tuple sản phẩm `(b, mã, tên)` vì nó là tiền tố ngắn hơn. `bisect_right` vì thế không nhảy qua nhóm sản phẩm giá đúng bằng `b`; đầu cuối lát cắt sẽ loại nhầm các sản phẩm ở biên trên.

## 4. Các bẫy dữ liệu

1. **Đúng bằng hai đầu:** khoảng 3.990.000–8.990.000 trả về 5 sản phẩm, gồm cả hai sản phẩm giá 3.990.000 và hai sản phẩm giá 8.990.000.
2. **Khoảng ngược:** `từ > đến` báo lỗi với hai giá đã định dạng. Khoảng hợp lệ nhưng không có sản phẩm trả về lát cắt rỗng.
3. **Ngân sách:** nhỏ hơn giá thấp nhất thì dòng vừa túi tiền là `không có`; lớn hơn hoặc bằng giá cao nhất thì dòng vượt ngân sách là `không có`. Danh mục rỗng thì cả hai đều `không có`.
4. **Thêm cùng giá:** `bisect_left(catalog, (price + 1,))` chèn sau toàn bộ nhóm cùng giá. NK1009 giá 3.990.000 nằm sau NK1002 và NK1005. Mã trùng, mã sai, giá sai hoặc tên sai đều không chèn.
5. **Danh mục lớn:** tìm vị trí bằng bisect là logarithmic; không duyệt toàn danh mục trong các hàm lọc/gợi ý.

## 5. Độ phức tạp

Gọi `n` là số sản phẩm, `k` là số phần tử kết quả:
- Tìm mốc bằng `bisect_left`/`bisect_right`: `O(log n)`.
- Lọc bằng lát cắt: `O(log n + k)` do phải tạo danh sách kết quả.
- Gợi ý ngân sách: `O(log n)` thời gian, `O(1)` bộ nhớ phụ.
- Thêm: tìm vị trí `O(log n)`, nhưng `list.insert` phải dịch phần tử nên tổng thể `O(n)` thời gian; bộ nhớ phụ `O(1)` (không tính phần cấp phát nội bộ).
