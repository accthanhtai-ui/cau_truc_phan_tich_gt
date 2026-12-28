"""Các hàm nghiệp vụ cho Nguyễn Kim Price Filter CLI."""
from bisect import bisect_left, bisect_right
import re

MAX_PRICE = 200_000_000


def check_price(value):
    """Đổi chuỗi giá có hoặc không có dấu chấm thành số nguyên hợp lệ."""
    text = str(value).strip()
    if not re.fullmatch(r"\d{1,3}(?:\.\d{3})*|\d+", text):
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    price = int(text.replace(".", ""))
    if not 0 <= price <= MAX_PRICE:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return price


def make_catalog():
    """Tạo danh mục mẫu đã được xếp theo (giá, mã, tên)."""
    return [
        (2_490_000, "NK1007", "Nồi chiên không dầu"),
        (3_990_000, "NK1002", "Máy lọc không khí"),
        (3_990_000, "NK1005", "Lò vi sóng"),
        (6_490_000, "NK1001", "Máy giặt 8kg"),
        (8_990_000, "NK1004", "Tủ lạnh 300L"),
        (8_990_000, "NK1008", "Điều hòa 1HP"),
        (12_990_000, "NK1003", "Tivi 55 inch"),
        (24_990_000, "NK1006", "Laptop văn phòng"),
    ]


def format_price(price):
    """Định dạng tiền theo dấu chấm phân cách hàng nghìn."""
    return f"{price:,}".replace(",", ".") + "đ"


def format_product(product, index):
    """Tạo một dòng sản phẩm có số thứ tự bắt đầu từ 1."""
    price, code, name = product
    return f"{index}. {code} | {name} | {format_price(price)}"


def filter_range(catalog, price_from, price_to):
    """Lọc đóng [price_from, price_to] bằng bisect và lát cắt."""
    if price_from > price_to:
        raise ValueError(
            f"Khoảng giá không hợp lệ: {format_price(price_from)} - {format_price(price_to)}"
        )
    start = bisect_left(catalog, (price_from,))
    end = bisect_left(catalog, (price_to + 1,))
    return catalog[start:end]


def filter_below(catalog, price):
    """Lấy sản phẩm có giá nhỏ hơn hẳn price."""
    end = bisect_left(catalog, (price,))
    return catalog[:end]


def filter_from(catalog, price):
    """Lấy sản phẩm có giá lớn hơn hoặc bằng price."""
    start = bisect_left(catalog, (price,))
    return catalog[start:]


def suggest_budget(catalog, budget):
    """Trả về (đắt nhất không quá ngân sách, rẻ nhất vượt ngân sách)."""
    position = bisect_left(catalog, (budget + 1,))
    affordable = catalog[position - 1] if position else None
    over_budget = catalog[position] if position < len(catalog) else None
    return affordable, over_budget


def add_product(catalog, price, code, name):
    """Kiểm tra và thêm sản phẩm; trả về vị trí 1-based."""
    if not isinstance(price, int) or isinstance(price, bool) or not 0 <= price <= MAX_PRICE:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    if not re.fullmatch(r"NK\d{4}", str(code)):
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")
    if any(item[1] == code for item in catalog):
        raise ValueError(f"Mã sản phẩm đã có: {code}")
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")
    product = (price, code, name.strip())
    position = bisect_left(catalog, (price + 1,))
    catalog.insert(position, product)
    return position + 1
