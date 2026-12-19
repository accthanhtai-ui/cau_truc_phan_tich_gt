
"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""

import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {
        "orders": {},
        "by_phone": {},
        "next": 1
    }

    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3")
    ):
        add_order(book, phone, items)

    return book


def chuan_hoa_sdt(phone_text):
    """Xóa khoảng trắng và kiểm tra số điện thoại."""
    phone = "".join(phone_text.split())

    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    return phone



def parse_items(text):
    """Phân tích danh sách thuốc và kiểm tra thuốc trùng."""

    danh_sach = []
    thuoc_da_gap = set()

    for dong in text.split(","):
        dong = dong.strip()

        # Bắt buộc có khoảng trắng trước chữ x
        # Ví dụ hợp lệ: PARA x2, AMOX x1
        match = re.fullmatch(
            r"([A-Za-z0-9]{2,8})\s+x\s*(\d+)",
            dong,
            re.IGNORECASE
        )

        if match is None:
            raise ValueError(
                f"Dòng thuốc sai dạng: {dong}"
            )

        ma_thuoc = match.group(1).upper()
        so_luong = int(match.group(2))

        if not 1 <= so_luong <= 10:
            raise ValueError(
                f"Dòng thuốc sai dạng: {dong}"
            )

        if ma_thuoc in thuoc_da_gap:
            raise ValueError(
                f"Thuốc lặp trong đơn: {ma_thuoc}"
            )

        thuoc_da_gap.add(ma_thuoc)
        danh_sach.append((ma_thuoc, so_luong))

    return danh_sach


def add_order(book, phone_text, items_text):
    """Tạo đơn mới và trả về mã đơn DTxxxx."""

    # Kiểm tra số điện thoại trước
    phone = chuan_hoa_sdt(phone_text)

    # Kiểm tra toàn bộ danh sách thuốc
    items = parse_items(items_text)

    # Chỉ tạo mã sau khi dữ liệu hợp lệ
    order_id = f"DT{book['next']:04d}"

    # Lưu thông tin đơn
    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    # Gom đơn theo khách bằng setdefault
    book["by_phone"].setdefault(phone, []).append(order_id)

    # Tăng mã đơn tiếp theo
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """Trả về danh sách mã đơn của khách theo thứ tự tạo."""

    phone = chuan_hoa_sdt(phone_text)

    if phone not in book["by_phone"]:
        raise ValueError(
            f"Khách {phone} chưa có đơn"
        )

    return book["by_phone"][phone].copy()


def top_medicine(book, phone_text):
    """Tìm thuốc khách mua nhiều nhất."""

    phone = chuan_hoa_sdt(phone_text)

    if phone not in book["by_phone"]:
        raise ValueError(
            f"Khách {phone} chưa có đơn"
        )

    tong_thuoc = {}

    # Chỉ duyệt các đơn của khách đang tra cứu
    for order_id in book["by_phone"][phone]:
        order = book["orders"][order_id]

        for ma_thuoc, so_luong in order["items"]:

            if ma_thuoc not in tong_thuoc:
                tong_thuoc[ma_thuoc] = 0

            tong_thuoc[ma_thuoc] += so_luong

    # Nếu bằng nhau, max chọn thuốc xuất hiện trước
    ma_thuoc = max(
        tong_thuoc,
        key=tong_thuoc.get
    )

    return ma_thuoc, tong_thuoc[ma_thuoc]


def cancel_order(book, order_text):
    """Hủy đơn và trả về số điện thoại của khách."""

    order_id = order_text.strip().upper()

    if order_id not in book["orders"]:
        raise ValueError(
            f"Không có đơn {order_id}"
        )

    # Lấy số điện thoại của khách
    phone = book["orders"][order_id]["phone"]

    # Xóa đơn khỏi dict orders
    del book["orders"][order_id]

    # Xóa mã đơn khỏi danh sách của khách
    book["by_phone"][phone].remove(order_id)

    # Xóa khách nếu không còn đơn nào
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
