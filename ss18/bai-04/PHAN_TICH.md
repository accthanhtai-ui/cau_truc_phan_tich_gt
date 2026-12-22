
# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Lựa chọn menu (chuỗi), danh sách hành khách (list) | In danh sách theo thứ tự ưu tiên: số thứ tự, mã vé, nhóm, ghế | Danh sách rỗng: `Không còn khách chờ`. Không làm thay đổi danh sách ban đầu. |
| 2. Check-in hành khách | Mã vé (str), nhóm (str), ghế (str) | `Đã check-in <mã vé>` | Mã vé sai: `Mã vé phải có dạng VJ và 4 chữ số`. Trùng mã: `Hành khách đã check-in: <mã>`. Nhóm sai: `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`. Ghế sai: `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`. Trùng ghế: `Ghế <ghế> đã có người`. |
| 3. Mời khách lên máy bay | Số lượng khách muốn mời (str), danh sách hành khách (list) | `Mời lên máy bay: <mã>, <mã>`; xóa khách được mời khỏi danh sách chờ | k = 0, k lớn hơn số khách, nhập chữ hoặc dữ liệu không hợp lệ: `Số khách phải từ 1 đến <n>`. |
| 4. Thoát | Lựa chọn menu (str) | `Còn <n> khách chờ. Tạm biệt!` | Lựa chọn không hợp lệ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

### Các trường hợp dữ liệu cần kiểm tra

- Mã vé: phải có dạng VJ và 4 chữ số; không phân biệt chữ hoa, chữ thường.
- Nhóm: chỉ chấp nhận Hỗ trợ đặc biệt, SkyBoss, Thường; không phân biệt chữ hoa, chữ thường.
- Ghế: hàng từ 1 đến 40, chữ từ A đến F; không phân biệt chữ hoa, chữ thường.
- Mã vé không được trùng với hành khách đã check-in.
- Ghế không được trùng với hành khách đã check-in.
- Số khách mời phải từ 1 đến số khách đang chờ.
- Danh sách có thể rỗng sau khi mời hết khách.
- Khi xem thứ tự lên máy bay, chỉ sắp xếp trên bản sao, không thay đổi danh sách check-in gốc.

## 2. Luồng chương trình

1. Bắt đầu chương trình.
2. Khởi tạo danh sách hành khách bằng hàm `make_passengers()`.
3. Hiển thị menu gồm 4 chức năng.
4. Nhận lựa chọn từ người dùng.
5. Xử lý theo lựa chọn:

   - **Chọn 1:** Gọi `boarding_order()` để tạo bản sao và sắp xếp danh sách bằng Insertion Sort. In thứ tự lên máy bay. Nếu danh sách rỗng, in `Không còn khách chờ`.
   - **Chọn 2:** Nhập mã vé, nhóm và ghế. Gọi `check_in()` để kiểm tra dữ liệu. Nếu hợp lệ thì thêm hành khách vào danh sách và thông báo thành công. Nếu không hợp lệ thì in lỗi.
   - **Chọn 3:** Nhập số lượng khách muốn mời. Gọi `board()` để kiểm tra số lượng, sắp xếp danh sách và lấy k khách đầu tiên. Xóa những khách đã được mời khỏi danh sách chờ rồi in mã vé.
   - **Chọn 4:** In số khách còn chờ và kết thúc chương trình.
   - **Lựa chọn khác:** In thông báo lựa chọn không hợp lệ và quay lại menu.

6. Nếu chưa chọn thoát, quay lại bước 3.
7. Kết thúc chương trình.

## 3. Khóa so sánh ba tiêu chí

Thứ tự lên máy bay được xác định dựa trên ba tiêu chí:

### Tiêu chí 1: Nhóm ưu tiên

Thứ tự ưu tiên từ cao xuống thấp:

1. Hỗ trợ đặc biệt.
2. SkyBoss.
3. Thường.

Sử dụng hàm `group_rank()` để chuyển nhóm thành số:

| Nhóm | Giá trị |
|---|---:|
| Hỗ trợ đặc biệt | 0 |
| SkyBoss | 1 |
| Thường | 2 |

Giá trị càng nhỏ thì mức độ ưu tiên càng cao.

### Tiêu chí 2: Hàng ghế

- Hàng ghế lớn hơn được lên trước.
- Ví dụ: hàng 31 đứng trước hàng 12.
- Sử dụng dấu âm `-row` để sắp xếp hàng ghế theo thứ tự giảm dần.

### Tiêu chí 3: Chữ ghế

- Trong cùng một hàng, chữ ghế được sắp xếp tăng dần từ A đến F.
- Ví dụ: 31A đứng trước 31F.

### Khóa so sánh

```python
(group_rank(passenger[1]), -row, letter)
```

Trong đó:

- `group_rank(passenger[1])`: thứ tự ưu tiên của nhóm.
- `-row`: hàng ghế giảm dần.
- `letter`: chữ ghế tăng dần.

Python so sánh tuple lần lượt từ trái sang phải. Khi tiêu chí trước bằng nhau mới xét đến tiêu chí tiếp theo.

Ví dụ:

| Hành khách | Khóa so sánh |
|---|---|
| VJ1004 - Hỗ trợ đặc biệt - 18B | (0, -18, B) |
| VJ1002 - SkyBoss - 2A | (1, -2, A) |
| VJ1006 - SkyBoss - 1C | (1, -1, C) |
| VJ1005 - Thường - 31A | (2, -31, A) |
| VJ1003 - Thường - 31F | (2, -31, F) |
| VJ1001 - Thường - 12C | (2, -12, C) |

## 4. Insertion Sort: giải thuật, lưu đồ, chạy tay

### 4.1. Ý tưởng giải thuật

Insertion Sort là thuật toán sắp xếp chèn. Thuật toán chia danh sách thành hai phần: phần đã sắp xếp và phần chưa sắp xếp.

Các bước thực hiện:

1. Xem phần tử đầu tiên là phần đã sắp xếp.
2. Lấy phần tử tiếp theo làm phần tử cần chèn.
3. So sánh khóa của phần tử cần chèn với các phần tử đứng trước.
4. Dịch các phần tử có khóa lớn hơn sang phải.
5. Chèn phần tử cần chèn vào đúng vị trí.
6. Lặp lại cho đến khi hết danh sách.

### 4.2. Mã giả

```text
InsertionSort(passengers):
    result = sao_chép(passengers)

    for i từ 1 đến n - 1:
        current = result[i]
        j = i - 1

        while j >= 0 và key(result[j]) > key(current):
            result[j + 1] = result[j]
            j = j - 1

        result[j + 1] = current

    return result
```

### 4.3. Lưu đồ thuật toán

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo bản sao danh sách hành khách]
    B --> C[Đặt i = 1]
    C --> D{i < n?}
    D -- Không --> J[Trả về danh sách đã sắp xếp]
    D -- Có --> E[Lấy current = result i, j = i - 1]
    E --> F{j >= 0 và key result j > key current?}
    F -- Có --> G[Dịch result j sang phải]
    G --> H[j = j - 1]
    H --> F
    F -- Không --> I[Chèn current vào vị trí j + 1]
    I --> K[i = i + 1]
    K --> D
    J --> L([Kết thúc])
```

### 4.4. Chạy tay trên 6 khách mẫu

**Danh sách ban đầu:**

| Vị trí | Mã vé | Nhóm | Ghế |
|---:|---|---|---|
| 1 | VJ1001 | Thường | 12C |
| 2 | VJ1002 | SkyBoss | 2A |
| 3 | VJ1003 | Thường | 31F |
| 4 | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 5 | VJ1005 | Thường | 31A |
| 6 | VJ1006 | SkyBoss | 1C |

**Lần 1: Chèn VJ1002**

- So sánh VJ1002 (SkyBoss) với VJ1001 (Thường).
- SkyBoss có mức ưu tiên cao hơn nên dịch VJ1001 sang phải.
- Chèn VJ1002 vào đầu danh sách.

Kết quả:

`VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006`

**Lần 2: Chèn VJ1003**

- VJ1003 và VJ1001 cùng nhóm Thường.
- Hàng 31 lớn hơn hàng 12 nên VJ1003 đứng trước VJ1001.

Kết quả:

`VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006`

**Lần 3: Chèn VJ1004**

- VJ1004 thuộc nhóm Hỗ trợ đặc biệt.
- Nhóm này có mức ưu tiên cao nhất nên dịch các khách đứng trước sang phải.
- Chèn VJ1004 vào đầu danh sách.

Kết quả:

`VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006`

**Lần 4: Chèn VJ1005**

- VJ1005 và VJ1001, VJ1003 cùng nhóm Thường.
- Ghế 31A có hàng lớn hơn 12C và chữ A đứng trước F.
- VJ1005 được chèn trước VJ1003 và VJ1001.

Kết quả:

`VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006`

**Lần 5: Chèn VJ1006**

- VJ1006 và VJ1002 cùng nhóm SkyBoss.
- Hàng 1 nhỏ hơn hàng 2 nên VJ1006 đứng sau VJ1002.
- Tuy nhiên, VJ1006 vẫn đứng trước nhóm Thường.

Kết quả cuối cùng:

`VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001`

### 4.5. Bảng kết quả sau từng lần chèn

| Lần chèn | Danh sách sau khi sắp xếp |
|---|---|
| Ban đầu | VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006 |
| 1 - VJ1002 | VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006 |
| 2 - VJ1003 | VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006 |
| 3 - VJ1004 | VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006 |
| 4 - VJ1005 | VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006 |
| 5 - VJ1006 | VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001 |

### 4.6. Độ phức tạp

Gọi n là số lượng hành khách.

| Trường hợp | Độ phức tạp |
|---|---|
| Tốt nhất | O(n) |
| Trung bình | O(n²) |
| Xấu nhất | O(n²) |
| Bộ nhớ phụ | O(n) |

Insertion Sort phù hợp với bài toán vì danh sách check-in thường gần như đã được sắp xếp. Thuật toán đơn giản, dễ triển khai và hiệu quả khi số lượng phần tử nhỏ hoặc danh sách gần có thứ tự.
