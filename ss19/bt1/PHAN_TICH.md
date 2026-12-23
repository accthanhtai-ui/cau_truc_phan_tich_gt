# PHÂN TÍCH – BT1: Trộn thứ tự lên xe

## 1. Chạy tay mã Legacy

Ban đầu:

- `app = [V512@07:05, V430@07:20, V601@08:00]`
- `counter = [V108@07:05, V220@07:40, V305@09:10]`
- `result = []`

| Vòng | app còn lại trước vòng | counter còn lại trước vòng | Cặp được so sánh | Nhánh và result sau vòng |
|---|---|---|---|---|
| 1 | V512@07:05, V430@07:20, V601@08:00 | V108@07:05, V220@07:40, V305@09:10 | (07:05,V512) <= (07:05,V108) | Sai vì tuple so tiếp mã vé: V512 > V108. Lấy V108; `result=[V108]` |
| 2 | V512@07:05, V430@07:20, V601@08:00 | V220@07:40, V305@09:10 | (07:05,V512) <= (07:40,V220) | Đúng. Lấy V512; `result=[V108,V512]` |
| 3 | V430@07:20, V601@08:00 | V220@07:40, V305@09:10 | (07:20,V430) <= (07:40,V220) | Đúng. Lấy V430; `result=[V108,V512,V430]` |
| 4 | V601@08:00 | V220@07:40, V305@09:10 | (08:00,V601) <= (07:40,V220) | Sai. Lấy V220; `result=[V108,V512,V430,V220]` |
| 5 | V601@08:00 | V305@09:10 | (08:00,V601) <= (09:10,V305) | Đúng. Lấy V601; `result=[V108,V512,V430,V220,V601]` |

Sau vòng `while`, `app=[]`, `counter=[V305@09:10]`.

Hai vòng `for` cuối của mã cũ:

1. `for time, code in app`: không chạy vì `app` rỗng.
2. `for time, code in app`: cũng lặp nhầm `app`, không chạy. Đúng ra vòng thứ hai phải duyệt `counter`, nên V305 bị bỏ lại.

Nếu quầy hết trước ứng dụng thì lỗi này vẫn xảy ra theo chiều ngược lại: phần tử còn trong `app` đã được duyệt ở vòng `for` thứ nhất, nên có thể không lộ lỗi thiếu khách; tuy nhiên vòng thứ hai vẫn sai và không xử lý `counter`. Với dữ liệu hiện tại, quầy còn V305 nên việc lặp `app` lần hai làm mất V305.

## 2. Nguyên nhân và cách sửa

- `app[0] <= counter[0]` so sánh **toàn bộ tuple** theo thứ tự từ trái sang phải. Khi giờ bằng nhau, Python so tiếp mã vé; `"V512" <= "V108"` là sai, vì vậy V108 được lấy trước.
- Chỉ so giờ đặt: `app[i][0] <= counter[j][0]`. Dấu `<=` cũng bảo đảm ứng dụng được ưu tiên khi giờ bằng nhau.
- `pop(0)` làm thay đổi list đầu vào. Vì vậy sau khi gọi, số phần tử còn lại bị giảm; kịch bản này còn `app` 0 vé và `counter` 1 vé (V305).
- `pop(0)` trên list dài n cần dời các phần tử còn lại sang trái, tối đa n−1 lần dịch chuyển, tức O(n) cho một lần lấy đầu. Lấy đầu nhiều lần có thể khiến tổng thời gian thành O(n²).
- Dùng hai chỉ số `i`, `j` để đọc dữ liệu, không xóa phần tử. Mỗi bước tăng một chỉ số; khi một bên hết, nối lần lượt phần còn lại của **cả app và counter**.

## 3. Đối chiếu các bước trộn B1–B5

| Bước | Việc cần làm | Lỗi Legacy |
|---|---|---|
| B1 | Khởi tạo list kết quả và hai chỉ số | Có `result`, nhưng không có chỉ số |
| B2 | So hai phần tử đầu theo đúng khóa giờ đặt | So toàn tuple, làm sai ưu tiên cùng giờ |
| B3 | Lấy phần tử nhỏ hơn và tiến chỉ số tương ứng | `pop(0)` xóa dữ liệu đầu vào |
| B4 | Khi một bên hết, thêm toàn bộ phần còn lại của bên kia | Hai vòng `for` đều duyệt `app`, bỏ `counter` |
| B5 | Trả list kết quả mới, giữ nguyên đầu vào | Trả kết quả nhưng đầu vào đã bị sửa |

## 4. Số phép so sánh và độ phức tạp

Với dữ liệu mẫu, các cặp giờ được so sánh 5 lần:

1. 07:05 với 07:05
2. 07:05 với 07:40
3. 07:20 với 07:40
4. 08:00 với 07:40
5. 08:00 với 09:10

Khi một bên hết, phần còn lại được nối mà không cần so sánh. Với A vé ứng dụng và C vé quầy, thời gian là O(A+C), bộ nhớ cho kết quả là O(A+C).

Nếu đổi quy định thành cùng giờ khách quầy lên trước, chỉ cần đổi đúng một ký tự: `<=` thành `<`. Khi bằng nhau, điều kiện `<` sai và nhánh quầy được chọn.

## 5. Bốn bộ dữ liệu thử bổ sung

| Trường hợp | app | counter | Kết quả mong đợi |
|---|---|---|---|
| Một nguồn rỗng | `[]` | `[(07:00,C1),(08:00,C2)]` | `[C1,C2]` |
| Cùng giờ ở đầu hai list | `[(07:05,A1)]` | `[(07:05,C1)]` | `[A1,C1]` |
| Quầy còn nhiều khi app hết | `[(07:00,A1)]` | `[(07:01,C1),(07:02,C2),(07:03,C3)]` | `[A1,C1,C2,C3]` |
| App còn nhiều khi quầy hết | `[(07:01,A1),(07:02,A2),(07:03,A3)]` | `[(07:00,C1)]` | `[C1,A1,A2,A3]` |

Kết quả chạy thật bằng `pytest -q`: **6 passed**. Chương trình chính in đúng:

```text
Thứ tự lên xe: V512, V108, V430, V220, V601, V305
Số khách: 6
Vé bán qua ứng dụng: 3 | Vé bán tại quầy: 3
```
