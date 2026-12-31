# PHÂN TÍCH BT2 – KIỂM TRA TÁC DỤNG PHỤ

## 1. Phân tích lỗi

- Với `ai_cheapest` và `args = ([30, 10, 20], 2)`, `before = list(args)` chỉ sao chép tuple tham số thành một list mới. `before[0] is args[0]` là **True**: cả hai cùng trỏ đến danh sách `[30, 10, 20]`.
- Sau `ai_cheapest`, vì `prices.sort()` sửa danh sách tại chỗ, cả `before[0]` và `args[0]` đều là `[10, 20, 30]`. Do hai biến tham chiếu cùng một danh sách, `old != new` là `False`.
- Cần chụp riêng từng tham số: list dùng `list(arg)`, dict dùng `dict(arg)`, kiểu khác giữ nguyên.
- `return "giữ nguyên dữ liệu"` trong mã cũ nằm bên trong vòng `for`, ngang mức với `if`. Vì vậy hàm kết luận ngay sau khi kiểm tra tham số đầu tiên, không kiểm tra tham số thứ hai. Đưa lệnh return này ra ngoài vòng lặp, sau khi đã xét hết tham số.
- `enumerate` mặc định đếm từ 0. Dùng `enumerate(..., start=1)` để số thứ tự bắt đầu từ 1.
- `ai_first([])` phát sinh `IndexError`; mã cũ không bắt ngoại lệ nên chương trình dừng. Bản sửa bắt ngoại lệ, vẫn so sánh dữ liệu, rồi nối `(hàm báo IndexError)` vào kết quả. Kết quả là `giữ nguyên dữ liệu (hàm báo IndexError)`.
- Ví dụ vừa sửa vừa báo lỗi: `def mutate_then_fail(items): items.append(9); raise ValueError()`. Với `([1],)`, kết quả mong đợi: `sửa tham số thứ 1: [1] → [1, 9] (hàm báo ValueError)`.

## 2. Các hàm AI có tác dụng phụ và cách viết tránh sửa dữ liệu

- `ai_cheapest`: `return sorted(prices)[:k]` thay cho `prices.sort(); return prices[:k]`.
- `ai_merge`: `return day_orders + night_orders` thay cho vòng lặp `append` vào `day_orders`.
- `ai_restock`: `new_stock = dict(stock); new_stock[code] = new_stock.get(code, 0) + quantity; return new_stock`.
- `ai_first`: không sửa dữ liệu; chỉ đọc phần tử đầu. Danh sách rỗng gây `IndexError` nhưng không phải tác dụng phụ.

## 3. Dữ liệu thử và ca gộp rỗng

`ai_merge([101, 102], [])` không thay đổi danh sách vì vòng lặp không có phần tử để append. Do đó công cụ báo giữ nguyên dữ liệu là đúng với lần gọi này. Một test chỉ dùng danh sách ca đêm rỗng sẽ bỏ sót tác dụng phụ; cần có dữ liệu đại diện cho nhánh thực sự thay đổi đầu vào.

## 4. Năm bộ thử bổ sung

Các bộ thử được cài trong `test_kiem_tra_tac_dung_phu.py`:

1. Hàm sửa tham số thứ hai: chỉ tham số thứ 2 thay đổi, phải báo `sửa tham số thứ 2`.
2. Hàm sửa cả hai tham số: phải báo tham số thứ 1 vì đó là tham số thay đổi đầu tiên.
3. Tham số không phải list/dict: giữ nguyên giá trị chụp ban đầu; nếu hàm gán lại phần tử trong `args` thì phát hiện được thay đổi.
4. Hàm không có tham số: chạy bình thường và trả `giữ nguyên dữ liệu`.
5. Hàm sửa rồi trả lại như cũ: kết quả cuối giống bản chụp nên báo `giữ nguyên dữ liệu` (công cụ kiểm tra trạng thái trước/sau, không theo dõi lịch sử thao tác).

Kết quả tự chạy: `7 passed` (năm tình huống trên cùng hai kiểm tra bổ sung về ngoại lệ sau khi sửa dữ liệu và ngoại lệ không sửa dữ liệu).
