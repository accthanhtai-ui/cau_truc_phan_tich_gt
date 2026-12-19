
"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""

import re
import sys


def parse_line(text):
    """Trả về (SKU in hoa, số lượng) từ chuỗi SKU xSỐ."""

    dong = text.strip()

    # SKU có 4-10 ký tự chữ hoặc số, bắt buộc có dấu x
    match = re.fullmatch(
        r"([A-Za-z0-9]{4,10})\s+x\s*(\d+)",
        dong,
        re.IGNORECASE
    )

    if match is None:
        raise ValueError(f"Dòng sản phẩm sai dạng: {dong}")

    sku = match.group(1).upper()
    so_luong = int(match.group(2))

    # Số lượng phải từ 1 đến 50
    if not 1 <= so_luong <= 50:
        raise ValueError(f"Dòng sản phẩm sai dạng: {dong}")

    return sku, so_luong


def add_item(cart, text):
    """Thêm sản phẩm, trùng SKU thì cộng số lượng."""

    sku, so_luong = parse_line(text)

    so_luong_moi = cart.get(sku, 0) + so_luong

    # Không cho phép tổng số lượng vượt quá 50
    if so_luong_moi > 50:
        raise ValueError(
            f"Mỗi sản phẩm tối đa 50 cái: {sku}"
        )

    # Dict giữ nguyên vị trí nếu SKU đã tồn tại
    cart[sku] = so_luong_moi

    return sku, so_luong_moi


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ, trả về số lượng đã bỏ."""

    sku = sku_text.strip().upper()

    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    so_luong = cart[sku]

    del cart[sku]

    return so_luong


def merge_lines(cart, pasted):
    """Gộp nhiều dòng; có lỗi thì giỏ không thay đổi."""

    # Phân tích tất cả dòng trước
    danh_sach = []

    for dong in pasted.split(";"):
        danh_sach.append(parse_line(dong))

    # Tạo giỏ tạm để kiểm tra tổng số lượng
    gio_tam = cart.copy()

    for sku, so_luong in danh_sach:
        tong = gio_tam.get(sku, 0) + so_luong

        if tong > 50:
            raise ValueError(
                f"Mỗi sản phẩm tối đa 50 cái: {sku}"
            )

        gio_tam[sku] = tong

    # Chỉ cập nhật giỏ thật khi tất cả dòng hợp lệ
    cart.clear()
    cart.update(gio_tam)

    return len(danh_sach)


def memory_report(sizes):
    """Đo bộ nhớ riêng vùng chứa của list, set và dict."""

    ket_qua = []

    for n in sizes:
        # Tạo n SKU khác nhau
        skus = [f"SKU{i:06d}" for i in range(n)]

        # Tạo ba cấu trúc chứa cùng n SKU
        list_data = list(skus)
        set_data = set(skus)
        dict_data = dict.fromkeys(skus, 1)

        # Chỉ đo vùng chứa, không tính các chuỗi bên trong
        list_size = sys.getsizeof(list_data)
        set_size = sys.getsizeof(set_data)
        dict_size = sys.getsizeof(dict_data)

        ket_qua.append(
            (n, list_size, set_size, dict_size)
        )

    return ket_qua
