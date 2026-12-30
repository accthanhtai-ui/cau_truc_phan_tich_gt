# PHÂN TÍCH – BE PEAK HOURS CLI

## 1. Phân tích input/output

Dữ liệu `make_trips()` là list gồm `n = 24` số nguyên không âm, chỉ số phần tử tương ứng giờ trong ngày từ 0 đến 23. Các hàm nghiệp vụ chỉ nhận dữ liệu qua tham số, không đọc bàn phím và không in màn hình.

| Chức năng/hàm | Input | Output thường | Trường hợp biên/lỗi |
|---|---|---|---|
| Xem số chuyến | `trips` | In từng dòng `<giờ>h: <số> chuyến`, sau cùng `Có <n> giờ` | Dữ liệu mẫu có 24 giờ; không thay đổi list |
| `check_window(k, n)` | Số giờ `k`, độ dài `n` | `True` nếu `k` là số nguyên và `1 <= k <= n` | Trả `False` với 0, số âm, lớn hơn n, chữ hoặc bool |
| `window_sums(trips, k)` | List chuyến và độ dài khung | List tổng của các khung theo thứ tự giờ bắt đầu | `k` không hợp lệ hoặc `k > n`: trả `[]`; `k = 1`: n tổng; `k = n`: một tổng |
| `busiest(trips, k)` | List chuyến và k | `(giờ_bắt_đầu, tổng)` của khung đông nhất | Không có khung hợp lệ: `None`; nếu bằng nhau chọn khung sớm nhất |
| `quietest(trips, k)` | List chuyến và k | `(giờ_bắt_đầu, tổng)` của khung vắng nhất | Không có khung hợp lệ: `None`; nếu bằng nhau chọn khung sớm nhất |
| `moving_average(trips, k)` | List chuyến và k | List trung bình từng khung, làm tròn 1 chữ số | k không hợp lệ: `[]`; k = 1 trả số chuyến từng giờ dạng trung bình |
| Menu 2/3/4 | k nhập từ bàn phím | In kết quả đúng định dạng đề | 0, 25, chữ: in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24`, quay lại menu |
| Thoát | Chọn 5 | `Tạm biệt!` | Kết thúc vòng lặp |

## 2. Luồng chương trình

1. Tạo list dữ liệu bằng `make_trips()`.
2. Hiển thị menu và đọc lựa chọn.
3. Nếu chọn 1, duyệt list và in số chuyến từng giờ.
4. Nếu chọn 2, 3 hoặc 4, đọc k; chuyển sang số nguyên và kiểm tra `1 <= k <= n`.
5. Nếu k sai, in thông báo lỗi và quay lại menu; nếu đúng, gọi hàm nghiệp vụ tương ứng và in kết quả.
6. Nếu chọn 5, in lời tạm biệt và kết thúc. Lựa chọn menu khác in lỗi, không làm chương trình dừng.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo dữ liệu chuyến]
    B --> C[Hiển thị menu và đọc lựa chọn]
    C --> D{Lựa chọn?}
    D -->|1| E[In chuyến từng giờ]
    D -->|2, 3, 4| F[Đọc k và kiểm tra]
    F --> G{k hợp lệ?}
    G -->|Không| H[In Lỗi: Số giờ phải là số nguyên từ 1 đến n]
    G -->|Có| I[Gọi hàm cửa sổ trượt phù hợp và in kết quả]
    D -->|5| J[In Tạm biệt]
    D -->|Khác| K[In lỗi lựa chọn]
    E --> C
    H --> C
    I --> C
    K --> C
    J --> L([Kết thúc])
```

## 3. Thuật toán `window_sums`

- **B1:** Kiểm tra k. Nếu k không phải số nguyên trong đoạn 1 đến n thì trả list rỗng.
- **B2:** Cộng k phần tử đầu tiên để có tổng của khung bắt đầu tại giờ 0.
- **B3:** Đưa tổng đầu tiên vào list kết quả.
- **B4:** Duyệt lần lượt các chỉ số `i` từ k đến n - 1.
- **B5:** Cộng chuyến của giờ mới `i` vào tổng hiện tại.
- **B6:** Trừ chuyến của giờ vừa rời cửa sổ `i - k`.
- **B7:** Lưu tổng mới. Tiếp tục đến hết dữ liệu rồi trả list kết quả.

### Lưu đồ cửa sổ trượt

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{1 <= k <= n?}
    B -->|Không| C[Trả list rỗng]
    B -->|Có| D[Tính tổng k phần tử đầu]
    D --> E[Lưu tổng đầu tiên]
    E --> F[i = k]
    F --> G{i < n?}
    G -->|Không| H[Trả list tổng]
    G -->|Có| I[Cộng trips[i], trừ trips[i-k]]
    I --> J[Lưu tổng mới, tăng i]
    J --> G
```

### Chạy tay với k = 3, năm khung đầu

| Khung | Giờ thêm vào | Giờ bỏ ra | Cách tính tổng mới | Tổng |
|---|---:|---:|---|---:|
| 0h–2h | 0, 1, 2 (khởi tạo) | Không có | 40 + 25 + 15 | 80 |
| 1h–3h | 3 | 0 | 80 + 10 - 40 | 50 |
| 2h–4h | 4 | 1 | 50 + 20 - 25 | 45 |
| 3h–5h | 5 | 2 | 45 + 60 - 15 | 90 |
| 4h–6h | 6 | 3 | 90 + 180 - 10 | 260 |

## 4. Số khung và các trường hợp biên

Với n giờ dữ liệu và khung k giờ, số khung liên tiếp là:

\[m = n - k + 1\]

Công thức áp dụng khi `1 <= k <= n`. Nếu k lớn hơn n thì không thể lấy đủ k giờ liên tiếp từ n phần tử, do đó không tồn tại khung hợp lệ và số khung bằng 0. Với dữ liệu 24 giờ:

- k = 1: `24 - 1 + 1 = 24` khung.
- k = 24: `24 - 24 + 1 = 1` khung, là `0h-23h`.
- k = 25 hoặc k = 0: không hợp lệ, các hàm trả list rỗng hoặc `None` theo kiểu kết quả.

## 5. Vì sao `busiest` dùng `>`?

Khởi tạo kết quả tốt nhất bằng khung đầu tiên. Khi duyệt các khung tiếp theo, chỉ cập nhật nếu tổng mới **lớn hơn** tổng tốt nhất (`>`). Nếu dùng `>=`, khi gặp một khung có tổng bằng nhau chương trình sẽ ghi đè khung trước bằng khung sau, trái yêu cầu chọn khung sớm nhất.

Ví dụ k = 1: giờ 8 có 510 chuyến và giờ 18 cũng có 510 chuyến. Dùng `>` thì kết quả vẫn là `8h-8h`; dùng `>=` sẽ cập nhật sang `18h-18h`. `quietest` dùng phép so sánh `<` với lý do tương tự.

## 6. So sánh hiệu năng

Với `n = 300.000`, `k = 100.000`, số khung là `200.001`.

- **Cách cũ:** mỗi khung cộng lại k phần tử, cần `k * (n-k+1) = 100.000 * 200.001 = 20.000.100.000` lượt cộng phần tử (bỏ qua tối ưu đặc biệt ở khung đầu). Độ phức tạp: **O(nk)**.
- **Cách cửa sổ trượt:** tính tổng đầu bằng 99.999 phép cộng; sau đó có 200.000 lần dịch cửa sổ, mỗi lần 1 phép cộng phần tử mới và 1 phép trừ phần tử cũ. Tổng cộng 299.999 phép cộng và 200.000 phép trừ, tức 499.999 phép toán cập nhật. Độ phức tạp: **O(n)**.

Cửa sổ trượt không cộng lại toàn bộ k phần tử ở mỗi vị trí; nó tái sử dụng tổng trước đó, nên phù hợp với dữ liệu lớn. Các hàm chỉ đọc list đầu vào, không sắp xếp hay sửa dữ liệu gốc.
