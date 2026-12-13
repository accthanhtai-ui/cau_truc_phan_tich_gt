"""Nghiệp vụ màn hình bếp Jollibee."""
from collections import deque
from time import perf_counter


class Board:
    """Bảng đơn hàng, chỉ giữ tối đa sáu đơn gần nhất."""
    def __init__(self, orders=None, next_number=6):
        self.orders = deque(orders or [], maxlen=6)
        self.next_number = next_number


def make_board():
    """Tạo màn hình mẫu gồm năm đơn."""
    orders = [
        ("JB001", "Gà giòn 2 miếng"),
        ("JB002", "Mì Ý sốt bò"),
        ("JB003", "Burger tôm"),
        ("JB004", "Gà giòn 1 miếng"),
        ("JB005", "Kem sundae"),
    ]
    return Board(orders, 6)


def keep_last_del(items, n):
    """Giữ N phần tử cuối bằng list và xóa đầu list khi đầy."""
    result = []
    for item in items:
        result.append(item)
        if len(result) > n:
            del result[0]
    return result


def keep_last_slice(items, n):
    """Giữ N phần tử cuối bằng cách cắt lát list."""
    result = []
    for item in items:
        result.append(item)
        if len(result) > n:
            result = result[-n:]
    return result


def keep_last_deque(items, n):
    """Giữ N phần tử cuối bằng deque(maxlen=N), không tự xóa."""
    result = deque(maxlen=n)
    for item in items:
        result.append(item)
    return list(result)


def add_order(board, dish):
    """Thêm món và trả về (mã, món bị đẩy ra hoặc None)."""
    name = dish.strip() if isinstance(dish, str) else ""
    if not name:
        return None, None, "Tên món không được để trống"
    if len(name) > 100:
        return None, None, "Tên món không được dài hơn 100 ký tự"

    removed = board.orders[0] if len(board.orders) == board.orders.maxlen else None
    code = f"JB{board.next_number:03d}"
    board.next_number += 1
    board.orders.append((code, name))
    return code, removed, None


def finish_order(board, code):
    """Bỏ đơn theo mã, không phân biệt chữ hoa/chữ thường."""
    target = code.strip().upper() if isinstance(code, str) else ""
    for order in board.orders:
        if order[0].upper() == target:
            board.orders.remove(order)
            return True
    return False


def measure_methods(total=20000, sizes=(1000, 2000, 4000)):
    """Đo thời gian thực tế (ms) của ba cách giữ N phần tử gần nhất."""
    data = range(total)
    rows = []
    for n in sizes:
        times = []
        for method in (keep_last_del, keep_last_slice, keep_last_deque):
            start = perf_counter()
            method(data, n)
            times.append((perf_counter() - start) * 1000)
        rows.append((n, *times))
    return rows
