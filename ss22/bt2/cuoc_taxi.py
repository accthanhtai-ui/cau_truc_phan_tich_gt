"""Các hàm nghiệp vụ cho Vinasun Fare CLI."""
from bisect import bisect_left
from decimal import Decimal, InvalidOperation
import re

# Đơn vị quãng đường là 0,1 km; ngưỡng thuộc bậc phía dưới.
LIMITS = [10, 100, 300]

# Đơn giá đồng/km. Mức xe 4 chỗ lấy theo bảng cước được nêu trong đề.
# Bảng xe 7 chỗ là cấu hình mặc định tham khảo của bài; có thể thay tại đây
# nếu giảng viên cung cấp bộ RATES khác.
RATES = {
    4: [12000, 15800, 13600, 11000],
    7: [14000, 16900, 14600, 12000],
}


def parse_distance(value):
    """Đổi chuỗi km thành số nguyên phần mười, không dùng float."""
    text = str(value).strip()
    if not re.fullmatch(r"\d+(?:\.\d)?", text):
        raise ValueError(
            "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )
    try:
        distance = int(Decimal(text) * 10)
    except (InvalidOperation, ValueError):
        raise ValueError(
            "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )
    if not 1 <= distance <= 9999:
        raise ValueError(
            "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )
    return distance


def validate_vehicle(vehicle):
    """Kiểm tra loại xe."""
    if vehicle not in (4, 7):
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return vehicle


def tier_of(distance_tenths):
    """Trả về số bậc 1–4; không dùng if/for/while."""
    return bisect_left(LIMITS, distance_tenths) + 1


def calculate_fare(distance_tenths, vehicle=4):
    """Tính cước lũy tiến, trả về (bậc cuối, tiền cước)."""
    validate_vehicle(vehicle)
    if not isinstance(distance_tenths, int) or not 1 <= distance_tenths <= 9999:
        raise ValueError(
            "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )
    rates = RATES[vehicle]
    first = min(distance_tenths, 10)
    second = max(0, min(distance_tenths, 100) - 10)
    third = max(0, min(distance_tenths, 300) - 100)
    fourth = max(0, distance_tenths - 300)
    fare = (first * rates[0] + second * rates[1] +
            third * rates[2] + fourth * rates[3]) // 10
    return tier_of(distance_tenths), fare


def calculate_many(distances, vehicle=4):
    """Tính nhiều chuyến; xác thực toàn bộ trước khi trả kết quả."""
    if not distances or not str(distances).strip():
        raise ValueError("Chưa nhập chuyến nào")
    values = str(distances).split(";")
    parsed = []
    for index, value in enumerate(values, 1):
        try:
            parsed.append(parse_distance(value))
        except ValueError as error:
            raise ValueError(f"Chuyến thứ {index}: {error}")
    validate_vehicle(vehicle)
    return [calculate_fare(distance, vehicle) for distance in parsed]


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_km(distance_tenths):
    return f"{distance_tenths // 10}.{distance_tenths % 10}"
