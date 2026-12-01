# PHÂN TÍCH BÀI GIẢM GIÁ HÀNG LOẠT

## 1. Phân tích Input / Output

### 1.1. `discounted_price(price, percent)`

- Input:
  - `price`: số nguyên, là giá gốc của một sản phẩm (đồng).
  - `percent`: số nguyên từ 1 đến 90.
- Output: một số nguyên là giá sau giảm, làm tròn xuống đến hàng nghìn và không thấp hơn 1.000 đồng.
- Nếu `percent` nhỏ hơn 1 hoặc lớn hơn 90 thì báo `ValueError` với thông báo `Phần trăm giảm phải từ 1 đến 90.`

### 1.2. `apply_discount_in_place(prices, percent)`

- Input:
  - `prices`: list các số nguyên, là giá của các sản phẩm.
  - `percent`: số nguyên từ 1 đến 90.
- Output: trả về `None`. Hàm sửa trực tiếp các phần tử trong list `prices`.
- Nếu phần trăm sai thì báo `ValueError` trước khi sửa list, vì vậy không có chuyện list bị giảm giá một nửa.
- Nếu `prices` là `[]` và phần trăm hợp lệ thì hàm vẫn chạy, không có phần tử nào cần sửa và trả về `None`.

### 1.3. `discounted_copy(prices, percent)`

- Input: `prices` là list số nguyên và `percent` là số nguyên từ 1 đến 90.
- Output: một list mới chứa giá sau giảm, giữ nguyên thứ tự sản phẩm.
- List gốc `prices` không thay đổi.
- Nếu phần trăm sai thì báo `ValueError`. Nếu list rỗng và phần trăm hợp lệ thì trả về `[]`.

### 1.4. `total_after_discount(prices, percent)`

- Input: `prices` là list số nguyên và `percent` là số nguyên từ 1 đến 90.
- Output: một số nguyên là tổng giá sau giảm của tất cả sản phẩm.
- Hàm chỉ cộng dồn vào một biến `total`, không tạo list mới.
- Nếu phần trăm sai thì báo `ValueError`. Nếu list rỗng và phần trăm hợp lệ thì kết quả là `0`.

## 2. Công thức làm tròn xuống đến nghìn đồng

Đầu tiên tính giá sau giảm bằng phép chia nguyên:

```python
gia_sau_giam = price * (100 - percent) // 100
```

Sau đó làm tròn xuống đến hàng nghìn:

```python
gia_sau_giam = (gia_sau_giam // 1000) * 1000
```

Cuối cùng, nếu giá thấp hơn 1.000 đồng thì nâng lên 1.000 đồng.

Với `percent = 15`:

| Giá gốc | Giá sau giảm trước khi làm tròn | Sau khi làm tròn xuống |
|---:|---:|---:|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

Không dùng `round()` vì đề yêu cầu luôn làm tròn xuống, không làm tròn gần nhất.

## 3. Sơ đồ list trong bộ nhớ

### 3.1. Sau `apply_discount_in_place(prices, 15)`

Chỉ có **một list**. Hàm sửa nội dung list đang có, không tạo list khác.

```text
Tên biến prices
      |
      v
  [220000, 84000, 1266000, 1000]
      ^
      |
  Vẫn là list ban đầu
```

### 3.2. Sau `discounted_copy(prices, 15)`

Có **hai list khác nhau**. `prices` trỏ tới list gốc, còn `result` trỏ tới list mới.

```text
prices ----------------> [259000, 99000, 1490000, 1500]

result ----------------> [220000, 84000, 1266000, 1000]
```

Vì tạo list mới nên giá gốc vẫn giữ nguyên để màn hình xem trước so sánh.

### 3.3. Sau `total_after_discount(prices, 15)`

Chỉ có **một list** là `prices`. Biến `total` chỉ giữ một số nguyên, không phải list.

```text
prices ----------------> [259000, 99000, 1490000, 1500]

total = 1571000
```

Hàm không cần lưu danh sách giá sau giảm vì chỉ cần kết quả tổng.

## 4. Kiểm tra phần trăm và trường hợp lỗi

Hàm `discounted_price` kiểm tra `percent` ở đầu hàm. Trong `discounted_copy`, mỗi sản phẩm được gọi qua `discounted_price` một lần. Với 200.000 sản phẩm, phần kiểm tra nằm trong `discounted_price` chạy **200.000 lần**. Các lần kiểm tra này đều là công việc hằng số nên không làm đổi Big-O: tổng thời gian vẫn là `O(n)`. Hàm `discounted_copy` còn kiểm tra một lần ở đầu để cả trường hợp list rỗng cũng báo lỗi nếu phần trăm không hợp lệ; một lần kiểm tra thêm không làm đổi Big-O.

`apply_discount_in_place` cũng kiểm tra phần trăm ngay đầu hàm, trước vòng lặp. Nếu phần trăm sai thì chương trình báo lỗi trước khi sửa bất kỳ giá nào. Vì vậy list không bị giảm giá một nửa.

## 5. Độ phức tạp Big-O

Gọi `n` là số sản phẩm trong gian hàng.

| Hàm | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| `discounted_price` | `O(1)` | `O(1)` | Chỉ tính một giá và dùng vài biến số nguyên. |
| `apply_discount_in_place` | `O(n)` | `O(1)` | Duyệt list và sửa từng phần tử ngay tại chỗ. |
| `discounted_copy` | `O(n)` | `O(n)` | Duyệt n sản phẩm và tạo list mới có n giá. |
| `total_after_discount` | `O(n)` | `O(1)` | Duyệt n sản phẩm, chỉ dùng biến tổng. |

Với 200.000 sản phẩm, `discounted_copy` tạo thêm một list chứa 200.000 phần tử. Hai hàm `apply_discount_in_place` và `total_after_discount` không tạo list mới.

Màn hình **Áp dụng** không nên gọi `discounted_copy` rồi gán đè vì cách đó tạo thêm list 200.000 phần tử, tốn bộ nhớ `O(n)`. Màn hình này cần sửa trực tiếp list cũ bằng `apply_discount_in_place`, dùng bộ nhớ phụ `O(1)`.

## 6. Lưu ý về giá trị trả về của hàm áp dụng

`apply_discount_in_place` chỉ sửa list cũ và trả về `None`, giống cách hoạt động của `list.sort()`.

Không viết:

```python
prices = apply_discount_in_place(prices, 15)
```

Vì khi đó `prices` nhận giá trị `None` và không còn trỏ tới list giá. Cách gọi đúng là:

```python
apply_discount_in_place(prices, 15)
```

Sau đó sử dụng chính biến `prices` để xem danh sách đã được cập nhật.

## 7. Ghi chú về tệp kiểm tra

`kiem_tra.py` trong gói này là tệp tự kiểm tra theo 5 nhóm yêu cầu mô tả trong đề. Không phải bản `kiem_tra.py` gốc tải từ kho giảng viên, do kho khởi đầu không truy cập được trong phiên tạo file. Khi có tệp gốc, nên thay tệp tự kiểm tra này bằng bản của giảng viên trước khi nộp.
