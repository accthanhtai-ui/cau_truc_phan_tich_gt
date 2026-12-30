# PHÂN TÍCH – AHAMOVE BATCH IMPORT CLI

## 1. Phân tích input/output

Mã hợp lệ có dạng `AH` theo sau bởi đúng sáu chữ số. `normalize()` bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa trước khi kiểm tra. Vị trí mã trong hệ thống tính từ 1.

| Chức năng/hàm | Input | Output thường | Trường hợp biên/lỗi |
|---|---|---|---|
| Xem mã đã nhập | `stock` | In từng dòng `<stt>. <mã>`, sau cùng `Có <n> mã` | Danh sách rỗng vẫn in `Có 0 mã`; không thay đổi list |
| `normalize(code)` | Một chuỗi mã | Trả mã đã bỏ khoảng trắng và viết hoa | Mã sai định dạng phát sinh `ValueError`; CLI in `Lỗi: Mã đơn không hợp lệ: <chuỗi đã nhập>` |
| `first_duplicate(codes)` | Lô mã | `None` nếu không lặp; nếu lặp trả `(vị_trí_lặp, vị_trí_đầu, mã)` | So sau chuẩn hóa nên khác hoa/thường vẫn là một mã; lô rỗng trả `None`; mã sai phát sinh `ValueError` |
| Kiểm tra lô | Một dòng mã cách nhau bằng dấu phẩy | In `Lô n mã: không có mã lặp` hoặc thông tin lần lặp đầu tiên | Lô trống: `Lỗi: Lô không có mã nào`; có mã sai: báo lỗi và không thêm gì |
| `import_batch(stock, codes, known, positions)` | Danh sách hiện tại và lô mới | Trả số mã thêm và list mã bị bỏ theo thứ tự gặp | Trùng trong lô hoặc đã có trong hệ thống đều bị bỏ; nếu bất kỳ mã nào sai, không cập nhật mã nào |
| `find_code(code, positions)` | Mã cần tra và từ điển vị trí | Trả vị trí hoặc `None` | Mã sai phát sinh `ValueError`; mã hợp lệ nhưng chưa có trả `None` |
| Thoát | Chọn 5 | `Hệ thống có <n> mã. Tạm biệt!` | Kết thúc vòng lặp |

## 2. Luồng chương trình

1. Khởi tạo `stock` bằng `make_stock()`.
2. Tạo `known = set(stock)` để kiểm tra tồn tại nhanh và `positions` để tra vị trí nhanh.
3. Hiển thị menu, đọc lựa chọn và xử lý chức năng tương ứng.
4. Khi nhận lô, tách chuỗi bằng dấu phẩy, chuẩn hóa và xác thực toàn bộ mã trước khi thay đổi dữ liệu.
5. Với kiểm tra lô, dùng `first_duplicate` để tìm lần lặp đầu tiên trong chính lô.
6. Với nhập lô, duyệt các mã đã chuẩn hóa; mã đã có trong `known` thì đưa vào danh sách bị bỏ, mã mới thì thêm vào `stock`, `known` và `positions` ngay lập tức.
7. Với tra mã, chuẩn hóa rồi tra `positions`.
8. Lựa chọn sai hoặc dữ liệu sai chỉ in thông báo lỗi; chương trình tiếp tục hiện menu. Chọn 5 thì in tổng số mã và thoát.

### Lưu đồ nhập lô

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Đọc dòng mã]
    B --> C{Lô rỗng?}
    C -->|Có| D[In Lỗi: Lô không có mã nào]
    C -->|Không| E[Tách và chuẩn hóa toàn bộ mã]
    E --> F{Có mã không hợp lệ?}
    F -->|Có| G[In lỗi, không cập nhật dữ liệu]
    F -->|Không| H[Duyệt từng mã đã chuẩn hóa]
    H --> I{Mã thuộc known?}
    I -->|Có| J[Thêm mã vào danh sách bị bỏ]
    I -->|Không| K[Thêm vào stock, known và positions]
    J --> L{Còn mã?}
    K --> L
    L -->|Có| H
    L -->|Không| M[In số đã nhập và số bị bỏ]
    D --> N([Quay lại menu])
    G --> N
    M --> N
```

## 3. Thuật toán `first_duplicate`

- **B1:** Tạo từ điển rỗng `da_gap`, dùng mã đã chuẩn hóa làm khóa và vị trí gặp đầu tiên làm giá trị.
- **B2:** Duyệt từng mã trong lô theo thứ tự, vị trí bắt đầu từ 1.
- **B3:** Chuẩn hóa mã trước khi so sánh.
- **B4:** Nếu mã đã có trong `da_gap`, trả ngay vị trí hiện tại, vị trí đã lưu và mã. Đây chính là lần lặp đầu tiên được phát hiện.
- **B5:** Nếu chưa có, lưu mã cùng vị trí hiện tại rồi tiếp tục.
- **B6:** Duyệt hết lô mà không gặp mã đã có thì trả `None`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo từ điển da_gap rỗng]
    B --> C[Lấy mã tiếp theo và vị trí]
    C --> D[Chuẩn hóa mã]
    D --> E{Mã đã có trong da_gap?}
    E -->|Có| F[Trả vị trí hiện tại, vị trí đầu và mã]
    E -->|Không| G[Lưu mã và vị trí vào da_gap]
    G --> H{Còn mã?}
    H -->|Có| C
    H -->|Không| I[Trả None]
```

### Chạy tay với lô 201, 202, 203, 202, 201

| Vị trí | Mã | Nội dung `da_gap` trước khi xử lý | Kết quả |
|---:|---|---|---|
| 1 | AH000201 | `{}` | Chưa có, lưu `AH000201: 1` |
| 2 | AH000202 | `{AH000201: 1}` | Chưa có, lưu `AH000202: 2` |
| 3 | AH000203 | `{AH000201: 1, AH000202: 2}` | Chưa có, lưu `AH000203: 3` |
| 4 | AH000202 | `{AH000201: 1, AH000202: 2, AH000203: 3}` | Đã có ở vị trí 2; trả `(4, 2, AH000202)` và dừng |
| 5 | AH000201 | Không xử lý vì đã dừng ở vị trí 4 | Không xét đến lần lặp thứ hai |

Kết quả in: `Lô 5 mã: mã thứ 4 lặp lại mã thứ 2 (AH000202)`.

## 4. Vì sao cần ba cấu trúc `stock`, `known`, `positions`?

| Cấu trúc | Kiểu | Trả lời câu hỏi | Cập nhật khi nào? |
|---|---|---|---|
| `stock` | List | Cần in danh sách theo đúng thứ tự nhập, thêm mã mới vào cuối và biết tổng số mã | Chỉ thêm mã hợp lệ, mới vào hệ thống |
| `known` | Set | Mã này đã tồn tại chưa? | Khởi tạo từ stock; thêm ngay khi stock nhận mã mới |
| `positions` | Dictionary | Mã đang ở vị trí số mấy? | Khởi tạo vị trí từ 1; gán vị trí `len(stock)` khi thêm mã mới |

Ba cấu trúc phải được cập nhật đồng bộ khi thêm một mã mới. Mã trùng không được thêm vào bất kỳ cấu trúc nào. `stock` giữ thứ tự hiển thị; `known` và `positions` cung cấp tra cứu trung bình O(1), tránh duyệt list nhiều lần. Trước khi nhập, toàn bộ lô được chuẩn hóa và xác thực; nhờ vậy lô có một mã sai sẽ không làm nhập dở các mã đứng trước nó.

## 5. Xử lý các bẫy dữ liệu

1. **Khác chữ hoa/thường hoặc thừa khoảng trắng:** chuẩn hóa trước khi so, ví dụ ` ah000201 ` và `AH000201` thành cùng một mã.
2. **Nhiều lần lặp:** duyệt từ trái sang phải và trả ngay khi phát hiện lần lặp đầu tiên. Với `201, 202, 203, 202, 201`, vị trí 4 lặp vị trí 2.
3. **Trùng trong lô và trùng hệ thống:** `known` được cập nhật ngay sau khi thêm mã mới, nên lần xuất hiện sau trong cùng lô cũng bị bỏ. Danh sách bị bỏ giữ đúng thứ tự gặp.
4. **Lô sai:** xác thực toàn bộ trước khi sửa `stock`, `known`, `positions`. Lô rỗng báo `Lô không có mã nào`; một mã sai làm cả lô bị từ chối.
5. **Lô lớn:** dùng set/dictionary tra cứu trung bình O(1), mỗi mã chỉ được duyệt số lần hữu hạn.

## 6. So sánh độ phức tạp

Gọi m là số mã trong lô, n là số mã đang có trong hệ thống.

| Thao tác | Cách cũ dùng list và so từng cặp | Cách mới dùng set/dictionary |
|---|---|---|
| Kiểm tra lô | O(m²) do mỗi mã so với các mã trước | O(m) trung bình với set/dictionary |
| Nhập lô | O((n+m)²) trong trường hợp phải tra list cho từng mã và kiểm tra trùng lô | O(n+m) trung bình nếu cần khởi tạo cấu trúc tra cứu; O(m) khi `known`, `positions` đã có sẵn |
| Tra một mã | O(n) do tìm tuần tự trong list | O(1) trung bình bằng dictionary |

Với lô 200.000 mã không lặp, cách cũ so từng mã với mọi mã đứng trước cần:

\[0 + 1 + 2 + \ldots + 199.999 = \frac{200.000 \times 199.999}{2} = 19.999.900.000\]

phép so sánh. Cách mới duyệt 200.000 mã một lượt, mỗi mã tra set rồi thêm vào set nếu chưa tồn tại: trung bình O(m). Tra mã trong hệ thống dùng `positions.get()` nên trung bình O(1). Độ phức tạp băm có thể xấu hơn trong trường hợp va chạm bất thường, nhưng với cách dùng set/dictionary thông thường, hiệu năng trung bình là tuyến tính cho cả lô.
