
"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng hàng 1-40 và chữ A-F; trả về (hàng, chữ)."""
    seat = str(text).strip().upper()

    if len(seat) < 2 or not seat[:-1].isdigit():
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    row = int(seat[:-1])
    letter = seat[-1]

    if row < 1 or row > 40 or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return row, letter


def group_rank(name):
    """Trả về thứ hạng nhóm, không phân biệt chữ hoa thường."""
    normalized = str(name).strip().casefold()

    for index, group in enumerate(GROUPS):
        if normalized == group.casefold():
            return index

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Kiểm tra dữ liệu và thêm hành khách vào danh sách."""
    ticket_code = str(ticket).strip().upper()

    if len(ticket_code) != 6 or not ticket_code.startswith("VJ") or not ticket_code[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0].upper() == ticket_code:
            raise ValueError(f"Hành khách đã check-in: {ticket_code}")

    rank = group_rank(group)
    normalized_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"

    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([ticket_code, normalized_group, normalized_seat])

    return ticket_code


def boarding_order(passengers):
    """Tạo danh sách mới theo thứ tự lên máy bay bằng Insertion sort."""
    result = [passenger[:] for passenger in passengers]

    def compare_key(passenger):
        row, letter = parse_seat(passenger[2])
        return group_rank(passenger[1]), -row, letter

    for index in range(1, len(result)):
        current = result[index]
        current_key = compare_key(current)
        position = index - 1

        while position >= 0 and compare_key(result[position]) > current_key:
            result[position + 1] = result[position]
            position -= 1

        result[position + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu danh sách và xóa họ khỏi danh sách chờ."""
    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError(
            f"Số khách phải từ 1 đến {len(passengers)}"
        )

    if k < 1 or k > len(passengers):
        raise ValueError(
            f"Số khách phải từ 1 đến {len(passengers)}"
        )

    ordered = boarding_order(passengers)
    selected = ordered[:k]
    ticket_codes = [passenger[0] for passenger in selected]

    selected_codes = set(ticket_codes)
    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in selected_codes
    ]

    return ticket_codes
