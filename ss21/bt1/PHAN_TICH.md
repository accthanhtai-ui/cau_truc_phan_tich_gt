# PHÂN TÍCH – BT1: Tìm mã tuyến

## 1. Chạy tay mã lỗi với `find_route(routes, "TD-11")`

Danh sách:

| Index | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Mã tuyến | BT-02 | Q1-01 | Q1-07 | Q3-02 | TD-05 | TD-11 |

Mã cũ dùng `lo = mid`, `hi = mid`. Quy ước độ dài đoạn đang xét là `hi - lo + 1`.

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn sau vòng |
|---:|---:|---:|---:|---|---|---:|
| 1 | 0 | 5 | 2 | Q1-07 | Q1-07 < TD-11, gán `lo = mid` = 2 | 4 |
| 2 | 2 | 5 | 3 | Q3-02 | Q3-02 < TD-11, gán `lo = mid` = 3 | 3 |
| 3 | 3 | 5 | 4 | TD-05 | TD-05 < TD-11, gán `lo = mid` = 4 | 2 |
| 4 | 4 | 5 | 4 | TD-05 | Q nhỏ hơn TD-11, gán `lo = mid` = 4 | 2 |
| 5 | 4 | 5 | 4 | TD-05 | Lặp lại, `lo` và `hi` không đổi | 2 |

Từ vòng 4, `mid = lo = 4`; phép gán `lo = mid` không làm đoạn ngắn đi.

## 2. Câu hỏi soát lỗi và dòng gây lỗi

Câu hỏi: **Sau mỗi vòng chưa tìm thấy, đoạn từ `lo` đến `hi` có ngắn đi ít nhất một phần tử không?**

Trả lời **không** từ vòng 4. Dòng gây lỗi là `lo = mid`. Vì `routes[mid]` đã được so sánh và nhỏ hơn `route`, vị trí `mid` cũng phải bị loại. Do đó phải chuyển sang `mid + 1`.

## 3. Chỉ sửa dòng trên rồi chạy `AA-00`

Sau khi đổi nhánh nhỏ hơn thành `lo = mid + 1`, nhánh còn lại vẫn đang sai là `hi = mid`. Với `AA-00`:

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài sau vòng |
|---:|---:|---:|---:|---|---|---:|
| 1 | 0 | 5 | 2 | Q1-07 | Q1-07 > AA-00, `hi = mid` = 2 | 3 |
| 2 | 0 | 2 | 1 | Q1-01 | Q1-01 > AA-00, `hi = mid` = 1 | 2 |
| 3 | 0 | 1 | 0 | BT-02 | BT-02 > AA-00, `hi = mid` = 0 | 1 |
| 4 | 0 | 0 | 0 | BT-02 | `hi = mid` = 0, đoạn không đổi | 1 |
| 5 | 0 | 0 | 0 | BT-02 | Lặp lại | 1 |

Dòng lỗi thứ hai là `hi = mid`. Vì `routes[mid]` đã lớn hơn `route`, phải loại luôn `mid` và đặt `hi = mid - 1`.

## 4. Vì sao ba lần tra đầu không treo?

- `Q1-07` nằm đúng vị trí giữa ban đầu nên hàm trả về ngay ở vòng đầu, chưa chạy nhánh cập nhật biên.
- `BT-02` và `Q1-01` đi vào nhánh `routes[mid] > route`, rồi nhánh `hi = mid` vẫn giảm `hi` ở các trạng thái cụ thể của hai lần tra này cho đến khi tìm thấy. Chúng chưa rơi vào trạng thái một phần tử mà `hi = mid` đứng yên.
- Một lỗi vòng lặp có thể chỉ xuất hiện với một số vị trí/giá trị biên; kiểm thử mỗi phần tử giữa là chưa đủ.

## 5. Chứng minh hàm đã sửa luôn dừng

Đặt `L = hi - lo + 1` là số phần tử trong đoạn đang xét. Khi chưa tìm thấy:
- Nếu `routes[mid] < route`, cập nhật `lo = mid + 1`; ít nhất vị trí `mid` bị loại, nên đoạn mới ngắn hơn ít nhất 1.
- Nếu `routes[mid] > route`, cập nhật `hi = mid - 1`; ít nhất vị trí `mid` bị loại, nên đoạn mới cũng ngắn hơn ít nhất 1.

Vì `L` là số nguyên không âm và giảm ít nhất 1 sau mỗi vòng chưa tìm thấy, cuối cùng đoạn rỗng (`lo > hi`) và hàm trả `None`.

## 6. Số vòng tối đa với 500 tuyến

Tối đa **9 vòng**, vì `2^8 = 256 < 500` và `2^9 = 512 >= 500`. Mỗi vòng giảm gần một nửa số phần tử; số vòng tối đa là `ceil(log2(500 + 1)) = 9`.

## 7. Độ phức tạp

- Thời gian: `O(log n)` do mỗi vòng thu hẹp đoạn còn tối đa khoảng một nửa.
- Bộ nhớ phụ: `O(1)` vì chỉ dùng một số biến chỉ số, không tạo list phụ.

## 8. Bộ dữ liệu kiểm thử và kết quả

| Trường hợp | List | Mã tìm | Mong đợi | Kết quả chạy |
|---|---|---|---:|---:|
| List rỗng | `[]` | `A` | `None` | `None` |
| Một tuyến, bằng | `["Q1-07"]` | `Q1-07` | `0` | `0` |
| Một tuyến, nhỏ hơn | `["Q1-07"]` | `A` | `None` | `None` |
| Một tuyến, lớn hơn | `["Q1-07"]` | `Z` | `None` | `None` |
| Hai tuyến, tuyến đầu | `["BT-02", "Q1-01"]` | `BT-02` | `0` | `0` |
| Hai tuyến, tuyến cuối | `["BT-02", "Q1-01"]` | `Q1-01` | `1` | `1` |
| Tuyến đầu/cuối | Danh sách 6 tuyến đề bài | `BT-02` / `TD-11` | `0` / `5` | `0` / `5` |
| Không có | Danh sách 6 tuyến đề bài | `Q2-04` / `AA-00` | `None` / `None` | `None` / `None` |

Các kết quả trên được xác nhận bằng bộ kiểm thử `pytest` trong thư mục `tests`.

## 9. Kết quả chạy kịch bản đề bài

```text
Tuyến Q1-07 -> 2
Tuyến BT-02 -> 0
Tuyến Q1-01 -> 1
Tuyến TD-11 -> 5
Tuyến Q2-04 -> None
Tuyến AA-00 -> None
```
