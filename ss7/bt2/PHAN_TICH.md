# PHÂN TÍCH – AHAMOVE ROUTE CLI

## 1. Input/Output và luồng chức năng

| Chức năng | Input | Xử lý | Output |
|---|---|---|---|
| Xem lộ trình | List tên điểm | Duyệt theo thứ tự | `1. Tên -> 2. Tên...`; rỗng thì báo trống |
| Chèn điểm | Vị trí 1..n+1, tên không rỗng | Mở rộng list, dịch từ cuối về, ghi tên vào ô trống | Vị trí chèn và số điểm dịch |
| Xóa điểm | Vị trí 1..n | Lưu tên, dịch phần sau sang trái, xóa ô cuối | Tên điểm bị xóa và số điểm dịch |
| Đảo ngược | Lộ trình | Đổi chỗ hai đầu tiến vào giữa | Số lần đổi chỗ |
| Xoay | k trong 1..n | Đảo prefix, đảo suffix, đảo cả list | Điểm thứ k trở thành điểm đầu và số lần đổi chỗ |

Luồng: tạo 5 điểm mẫu → lặp menu → kiểm tra lựa chọn và dữ liệu → gọi hàm nghiệp vụ → in kết quả → tiếp tục cho đến khi chọn 5. Hàm nghiệp vụ không dùng `input()` hoặc `print()`.

## 2. Trường hợp biên

- Chèn đầu: dịch n điểm; chèn cuối: dịch 0 điểm.
- Xóa đầu: dịch n-1 điểm; xóa cuối: dịch 0 điểm.
- Vị trí không phải số nguyên hoặc ngoài phạm vi: báo lỗi, không thay đổi list.
- Tên rỗng: không chèn.
- Xóa khi list rỗng: báo vị trí hợp lệ từ 1 đến 0.
- Xoay k=1: giữ nguyên, 0 lần đổi chỗ.
- Xoay k=n: điểm cuối lên đầu.
- Lộ trình dài: các vòng lặp tuyến tính, không tạo list mới.
- Menu chính/menu phụ sai: báo lỗi và quay lại menu.

## 3. Bảng số điểm phải dịch

Với lộ trình có n điểm:

| Thao tác | Vị trí đầu | Vị trí giữa (i) | Vị trí cuối |
|---|---:|---:|---:|
| Chèn | n điểm | n-i+1 điểm | 0 điểm |
| Xóa | n-1 điểm | n-i điểm | 0 điểm |

Chèn và xóa đều có thời gian O(n) trong trường hợp xấu, O(1) bộ nhớ phụ. Chèn cuối và xóa cuối cần O(1) thao tác dịch (việc mở rộng list có thể có chi phí cấp phát nội bộ).

## 4. Chạy tay `rotate_route` với k = 3

List ban đầu: `[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`.

Mục tiêu: `[Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành]`.

1. Đảo đoạn trước k (chỉ số 0..1): `[Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`.
2. Đảo đoạn từ k đến cuối (chỉ số 2..4): `[Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà]`.
3. Đảo toàn bộ (chỉ số 0..4): `[Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành]`.

Vì lần 1 đảo thứ tự prefix, lần 2 đảo thứ tự suffix; lần 3 đảo toàn bộ nên hai đoạn con trở về đúng thứ tự ban đầu, đồng thời suffix đứng trước prefix. Kết quả là phép xoay trái k-1 vị trí.

Số lần đổi chỗ chính xác:
`floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2)`, thuộc O(n). Bộ nhớ phụ O(1), chỉ dùng vài biến chỉ số. Cách cắt lát thường tạo list trung gian mới, cần O(n) bộ nhớ phụ.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `insert_stop`, `remove_stop` | O(n) | O(1) |
| `reverse_range`, `reverse_route` | O(n) | O(1) |
| `rotate_route` | O(n) | O(1) |
