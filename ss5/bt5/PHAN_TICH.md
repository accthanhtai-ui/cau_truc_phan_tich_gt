# Bài tập 5 – ZaloPay Wallet History CLI

## 1. Input/Output

| Chức năng | Input | Output / trường hợp biên |
|---|---|---|
| Xem số dư | Danh sách giao dịch | In số dư, phương pháp và số giao dịch. Tối đa 500 dùng đệ quy; trên 500 dùng vòng lặp. Với lịch sử ngắn in khoản CHI lớn nhất; không có CHI thì `None`/“Không có”. |
| Nạp hoặc chi | Loại NAP/CHI, số tiền nguyên dương | Tạo mã ZP kế tiếp, cập nhật số dư. Sai loại/số tiền báo lỗi. Chi lớn hơn số dư bị từ chối; chi đúng bằng số dư được phép. |
| Nạp lịch sử dài | Không có | Thêm 20.000 giao dịch giả lập. |
| Đo hiệu năng | Không có | Bảng thời gian cho 200, 400, 800; kiểm tra đệ quy với 5.000 giao dịch. |
| Thoát | Chọn 5 | Kết thúc. |

Menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

Khởi tạo bằng `make_txs()`, sau đó lặp menu. Chức năng 1 gọi `balance`; chức năng 2 đọc loại và số tiền rồi gọi `add_tx`; chức năng 3 nối thêm dữ liệu giả lập; chức năng 4 gọi benchmark và kiểm tra lỗi đệ quy; chức năng 5 kết thúc. Dữ liệu nhập sai chỉ làm hủy thao tác hiện tại, không dừng chương trình.

## 3. Call stack của `net_rec`

Với ba giao dịch, các lời gọi được xếp chồng như sau:

```text
net_rec(txs, 0)
  net_rec(txs, 1)
    net_rec(txs, 2)
      net_rec(txs, 3)  -> điều kiện cơ sở, trả 0
    trả kết quả giao dịch chỉ số 2 + 0
  trả kết quả giao dịch chỉ số 1 + kết quả trên
trả kết quả giao dịch chỉ số 0 + kết quả trên
```

Với n giao dịch, có n+1 khung gọi đồng thời (n khung xử lý và một khung cơ sở). Bộ nhớ phụ cho call stack là **O(n)**. Hàm dùng chỉ số tăng dần và không tạo list con.

5.000 giao dịch tạo độ sâu lời gọi lớn hơn giới hạn đệ quy mặc định nên Python ném `RecursionError`. Ghi giá trị thực tế trên máy bằng:

```python
import sys
print(sys.getrecursionlimit())
```

Không tăng giới hạn vì có thể làm tràn stack native hoặc gây lỗi tiến trình; cách đúng là chọn thuật toán vòng lặp cho dữ liệu dài.

## 4. So sánh hai cách

| Tiêu chí | Đệ quy `net_rec` | Vòng lặp `net_loop` |
|---|---|---|
| Thời gian | O(n) | O(n), thường nhanh hơn do ít overhead |
| Bộ nhớ phụ | O(n) do call stack | O(1) |
| Độ an toàn | Có giới hạn độ sâu, lịch sử lớn gây RecursionError | Phù hợp lịch sử lớn |
| Dùng trong bài | Lịch sử ≤ 500 | Lịch sử > 500 |

### Bảng benchmark

Chạy `python main.py`, chọn chức năng 4 để đo trực tiếp trên máy. Thời gian phụ thuộc CPU, phiên bản Python và tải hệ thống; bảng kết quả in ra là số đo thực tế, không nên chép số mẫu của máy khác. Chương trình lấy trung bình 100 lượt cho từng kích thước.
