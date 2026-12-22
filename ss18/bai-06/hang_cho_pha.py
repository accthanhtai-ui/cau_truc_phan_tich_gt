
"""Hàng chờ pha chế của The Coffee House: xếp theo giờ đặt, phục vụ đơn sớm nhất, đo hai cách xếp."""
import random
import sys
import timeit


def make_orders():
    """Có sẵn. Dữ liệu mẫu: list đơn (mã, giờ đặt HH:MM, món) theo thứ tự máy nhận đơn."""
    return [("CH101", "08:05", "Cà phê sữa đá"), ("CH102", "08:07", "Trà đào"), ("CH104", "08:06", "Bạc xỉu"),
            ("CH103", "08:07", "Latte"), ("CH105", "08:10", "Cold brew")]


def check_time(text):
    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")

    hour_text = text[:2]
    minute_text = text[3:]

    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")

    hour = int(hour_text)
    minute = int(minute_text)

    if hour < 7 or hour > 22 or minute < 0 or minute > 59:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")

    if hour == 22 and minute > 0:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")

    return text


def add_order(orders, code, time_text, drink):
    code = code.strip().upper()
    drink = drink.strip()

    if len(code) != 5 or not code.startswith("CH") or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")

    if any(order[0] == code for order in orders):
        raise ValueError(f"Mã đơn đã có: {code}")

    time_text = check_time(time_text)

    if not drink:
        raise ValueError("Tên món không được để trống")

    orders.append((code, time_text, drink))
    return code


def insertion_view(orders):
    result = list(orders)

    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        while j >= 0 and (result[j][1], result[j][0]) > (current[1], current[0]):
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def selection_view(orders):
    result = list(orders)
    n = len(result)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if (result[j][1], result[j][0]) < (result[min_index][1], result[min_index][0]):
                min_index = j

        if min_index != i:
            result[i], result[min_index] = result[min_index], result[i]

    return result


def serve(orders):
    if not orders:
        raise ValueError("Không có đơn chờ")

    earliest = insertion_view(orders)[0]
    orders.remove(earliest)

    return earliest


def bench(size):
    if size < 5:
        raise ValueError("Kích thước phải từ 5 trở lên")

    orders = []

    for i in range(size - 5):
        total_minutes = 7 * 60 + min(i, 14 * 60 + 59)
        hour = total_minutes // 60
        minute = total_minutes % 60
        time_text = f"{hour:02d}:{minute:02d}"
        code = f"CH{i:06d}"
        orders.append((code, time_text, "Cà phê"))

    for i in range(5):
        code = f"CH{size + i + 100000:06d}"
        orders.insert(0, (code, "22:00", "Trà sữa"))

    insertion_ms = timeit.timeit(
        lambda: insertion_view(orders), number=1
    ) * 1000

    selection_ms = timeit.timeit(
        lambda: selection_view(orders), number=1
    ) * 1000

    copied_size = sys.getsizeof(list(orders))

    return (
        size,
        round(insertion_ms, 2),
        round(selection_ms, 2),
        copied_size
    )
