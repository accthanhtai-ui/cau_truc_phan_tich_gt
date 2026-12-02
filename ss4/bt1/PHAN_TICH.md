# Bài tập 1 – Phân tích và sửa lỗi đếm cách đi

## 1. Liệt kê cách đi và trường hợp cơ sở

- **2 ô:** `1-1`, `2` → 2 cách.
- **3 ô:** `1-1-1`, `1-2`, `2-1` → 3 cách.
- **4 ô:** `1-1-1-1`, `1-1-2`, `1-2-1`, `2-1-1`, `2-2` → 5 cách.

Vì đang đứng ngay tại đích khi còn 0 ô nên `route_count(0) = 1` (cách đi rỗng).
Với 1 ô chỉ có thể bước 1 ô nên `route_count(1) = 1`.

`return cells` sai vì nó trả 0 cho 0 ô, trong khi phải trả 1; đồng thời với `cells < 0` nó trả số âm, không phải 0 cách. Trường hợp cơ sở đúng phải tách số âm, 0 và 1.

## 2. Ba câu hỏi kiểm tra mã cũ

1. **Cơ sở đúng chưa?** Chưa. `if cells <= 1: return cells` làm `route_count(0)=0`, và với số âm còn trả số âm.
2. **Phần ghép đúng chưa?** Có. Với `cells >= 2`, chọn bước đầu 1 hoặc 2 ô là hai trường hợp không trùng nhau, nên cộng hai kết quả con.
3. **Có tiến về cơ sở không?** Có với mọi `cells` nguyên: mỗi lời gọi giảm 1 hoặc 2. Số âm cũng dừng ngay ở điều kiện `cells <= 1`.

Với `cells` âm, mã cũ trả chính giá trị âm đó.

## 3. Cây lời gọi `route_count(5)` của mã cũ

```text
route_count(5)
├── route_count(4)
│   ├── route_count(3)
│   │   ├── route_count(2)
│   │   │   ├── route_count(1)
│   │   │   └── route_count(0)
│   │   └── route_count(1)
│   └── route_count(2)
│       ├── route_count(1)
│       └── route_count(0)
└── route_count(3)
    ├── route_count(2)
    │   ├── route_count(1)
    │   └── route_count(0)
    └── route_count(1)
```

Trong cây này, `route_count(3)` xuất hiện **2 lần**, `route_count(2)` xuất hiện **3 lần**. Các bài toán con giống nhau bị tính lại.

## 4. Đếm số lời gọi của bản đệ quy ngây thơ

Dùng biến đếm toàn cục, tăng 1 ngay khi hàm được gọi. Với trường hợp cơ sở `cells <= 1`, số lời gọi tổng cộng:

| n | Số cách đúng | Tổng số lời gọi |
|---:|---:|---:|
| 10 | 89 | 177 |
| 20 | 10.946 | 21.891 |
| 25 | 121.393 | 242.785 |

Công thức số lời gọi là `2 * route_count(n) - 1`. Do số cách tăng theo Fibonacci nên số lời gọi tăng theo hàm mũ, cỡ `O(2^n)` (chính xác hơn là `O(phi^n)`). Vì vậy n=40 tạo ra hàng trăm triệu lời gọi; n=80 còn lớn hơn rất nhiều, khiến chương trình tưởng như đứng yên.

## 5. Cải thiện bằng ghi nhớ kết quả

Chọn `@lru_cache(maxsize=None)`. Mỗi giá trị từ 0 đến 80 chỉ cần tính phần thân hàm một lần: **81 lần tính thật sự**. Các lần gọi sau lấy kết quả đã lưu. Thời gian `O(n)`, bộ nhớ `O(n)`.

Lưu ý: có 81 lần tính mới (cache miss), dù tổng số lần hàm được gọi gồm cả cache hit lớn hơn 81.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi |
|---:|---:|
| `route_count(0)` | `1` |
| `route_count(4)` | `5` |
| `route_count(-3)` | `0` |

## 7. Cách chạy

```bash
python li_xi.py
python kiem_tra.py
```
