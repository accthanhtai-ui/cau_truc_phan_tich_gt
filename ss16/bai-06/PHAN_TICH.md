
# PHÂN TÍCH VÀ THIẾT KẾ: GIỎ HÀNG HASAKI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Không cần nhập | Hiển thị SKU và số lượng theo thứ tự thêm lần đầu | Giỏ hàng trống nếu không có sản phẩm |
| 2. Thêm sản phẩm | Chuỗi SKU x số lượng | Hiển thị SKU và số lượng mới | Dòng sản phẩm sai dạng: <dòng>; Mỗi sản phẩm tối đa 50 cái: <SKU> |
| 3. Bỏ sản phẩm | Chuỗi SKU | Xóa sản phẩm khỏi giỏ | Giỏ không có <SKU> |
| 4. Dán nhiều dòng | Chuỗi các sản phẩm cách nhau dấu chấm phẩy | Gộp các sản phẩm hợp lệ, trả số dòng | Dòng sản phẩm sai dạng: <dòng>; Mỗi sản phẩm tối đa 50 cái: <SKU> |
| 5. Đo bộ nhớ | Không cần nhập | Hiển thị dung lượng list, set, dict với n = 1000, 10000, 100000 | Không có lỗi dữ liệu |
| 6. Thoát | Số 6 | Hiển thị lời chào tạm biệt và kết thúc | Không có |

### Các trường hợp biên

- SKU viết thường: tự động chuyển thành chữ hoa.
- SKU trùng: cộng số lượng vào sản phẩm đã có, không đổi vị trí.
- SKU dài dưới 4 hoặc trên 10 ký tự: báo sai dạng.
- Thiếu ký tự x: báo sai dạng.
- Số lượng bằng 0 hoặc lớn hơn 50: báo sai dạng.
- Số lượng thập phân: báo sai dạng.
- Tổng số lượng của một SKU vượt 50: từ chối và giữ nguyên giỏ.
- Dán nhiều dòng có một dòng sai: toàn bộ thao tác bị từ chối, giỏ không thay đổi.
- Xóa SKU không tồn tại: báo Giỏ không có <SKU>.

## 2. Luồng chương trình

### 2.1. Khởi tạo

- Tạo dict giỏ hàng ban đầu:
  - SRM0101: 2
  - TONER22: 1
- Hiển thị menu chính.

### 2.2. Xem giỏ

- Duyệt các phần tử trong dict.
- In SKU và số lượng.
- Thứ tự hiển thị là thứ tự thêm khóa lần đầu.

### 2.3. Thêm sản phẩm

- Nhận chuỗi SKU x số lượng.
- Kiểm tra định dạng bằng biểu thức chính quy.
- Chuyển SKU thành chữ hoa.
- Kiểm tra số lượng từ 1 đến 50.
- Lấy số lượng hiện tại bằng dict.get().
- Tính tổng số lượng mới.
- Nếu tổng vượt 50 thì báo lỗi.
- Nếu hợp lệ thì cập nhật dict.

### 2.4. Bỏ sản phẩm

- Nhận SKU cần xóa.
- Chuyển SKU thành chữ hoa.
- Kiểm tra SKU có trong dict hay không.
- Nếu không có thì báo lỗi.
- Nếu có thì xóa bằng del.

### 2.5. Dán nhiều dòng

- Tách chuỗi bằng dấu chấm phẩy.
- Phân tích và kiểm tra tất cả các dòng.
- Sao chép giỏ hàng sang một dict tạm.
- Cộng số lượng trên dict tạm.
- Kiểm tra giới hạn 50 cho từng SKU.
- Nếu có lỗi thì giữ nguyên giỏ hàng ban đầu.
- Nếu tất cả hợp lệ thì cập nhật giỏ hàng thật bằng dict tạm.

### 2.6. Đo bộ nhớ

- Tạo list, set và dict chứa cùng n SKU khác nhau.
- Sử dụng sys.getsizeof() để đo vùng chứa.
- In kết quả với n = 1000, 10000, 100000.

### 2.7. Thoát

- Nhập lựa chọn 6.
- In thông báo tạm biệt.
- Kết thúc vòng lặp.

## 3. Số đo bộ nhớ trên máy

Chạy chương trình bằng lệnh:

    python main.py

Chọn chức năng 5 để lấy số liệu thực tế.

| n | list (byte) | set (byte) | dict (byte) |
|---|---|---|---|
| 1000 | Điền số đo thực tế | Điền số đo thực tế | Điền số đo thực tế |
| 10000 | Điền số đo thực tế | Điền số đo thực tế | Điền số đo thực tế |
| 100000 | Điền số đo thực tế | Điền số đo thực tế | Điền số đo thực tế |

Lưu ý: sys.getsizeof() chỉ đo vùng chứa trực tiếp, không tính bộ nhớ của các chuỗi SKU bên trong.

## 4. Dict so với list các cặp

### Sử dụng dict

Dict lưu dữ liệu dưới dạng:

    {
        "SRM0101": 5,
        "TONER22": 1
    }

- SKU là khóa.
- Số lượng là giá trị.
- Tra cứu SKU trung bình O(1).
- Thêm hoặc cập nhật sản phẩm trung bình O(1).
- Dict giữ thứ tự thêm khóa.
- Khi cập nhật khóa đã tồn tại, vị trí của khóa không thay đổi.

### Sử dụng list các cặp

Ví dụ:

    [
        ("SRM0101", 5),
        ("TONER22", 1)
    ]

Muốn thêm sản phẩm:
- Phải duyệt list để tìm SKU đã tồn tại.
- Nếu tìm thấy thì cộng số lượng.
- Nếu không tìm thấy thì thêm phần tử mới.

Độ phức tạp:
- Tìm sản phẩm trùng: O(n).
- Thêm sản phẩm mới: O(n) do phải kiểm tra toàn bộ danh sách.
- Với n sản phẩm, mỗi lần thêm có thể phải duyệt hàng nghìn phần tử.

### So sánh

| Tiêu chí | List | Dict |
|---|---|---|
| Tìm SKU | O(n) | Trung bình O(1) |
| Thêm sản phẩm | O(n) | Trung bình O(1) |
| Gộp sản phẩm trùng | Phải duyệt | Tra cứu bằng khóa |
| Giữ thứ tự | Có | Có |
| Bộ nhớ | Thường ít hơn | Thường nhiều hơn |

## 5. Đánh đổi bộ nhớ và tốc độ

Dict và set thường sử dụng nhiều bộ nhớ hơn list do cần lưu bảng băm và các thông tin phục vụ tra cứu.

Tuy nhiên, dict có ưu điểm:
- Tra cứu sản phẩm nhanh.
- Gộp sản phẩm trùng nhanh.
- Cập nhật số lượng thuận tiện.
- Giữ thứ tự thêm sản phẩm lần đầu.

Với giỏ hàng sỉ có hàng chục nghìn sản phẩm, sử dụng dict là lựa chọn hợp lý.

Đổi thêm một phần bộ nhớ để giảm đáng kể thời gian tìm kiếm là đáng giá.

**Kết luận:** Dict phù hợp với bài toán giỏ hàng Hasaki vì vừa giúp gộp SKU trùng hiệu quả, vừa giữ thứ tự sản phẩm để khách hàng dễ đối chiếu.
