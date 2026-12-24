"""Các hàm nghiệp vụ cho CGV Showtimes CLI."""


def make_shows():
    """Tạo dữ liệu mẫu; mỗi suất có dạng [mã, phim, giờ, phòng, ghế trống]."""
    return [
        ["S01", "Lật Mặt 8", "19:30", "P3", 42],
        ["S02", "Doraemon", "09:15", "P1", 120],
        ["S03", "Lật Mặt 8", "09:15", "P2", 42],
        ["S04", "Mai", "21:50", "P1", 0],
        ["S05", "Doraemon", "14:00", "P2", 80],
        ["S06", "Mai", "19:30", "P1", 42],
    ]


def sort_shows(shows, criterion):
    """Trả về list mới theo tiêu chí 1, 2 hoặc 3; không sửa list đầu vào."""
    if criterion not in (1, 2, 3):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

    if criterion == 1:
        # Giờ tăng dần, sau đó phòng tăng dần.
        return sorted(shows, key=lambda show: (show[2], show[3]))

    if criterion == 2:
        # Chỉ đảo chiều số ghế bằng dấu âm; giờ và phòng vẫn tăng dần.
        return sorted(shows, key=lambda show: (-show[4], show[2], show[3]))

    # Tên phim A-Z, sau đó giờ tăng dần.
    return sorted(shows, key=lambda show: (show[1].casefold(), show[2]))


def available_shows(shows):
    """Trả về các suất còn ghế, theo tiêu chí 1."""
    remaining = [show for show in shows if show[4] > 0]
    return sort_shows(remaining, 1)


def book_ticket(shows, show_id, ticket_count):
    """Đặt vé và trả về (thành_công, thông_báo); không đọc/ghi màn hình."""
    target_id = str(show_id).strip().casefold()
    show = next((item for item in shows if item[0].casefold() == target_id), None)

    if show is None:
        return False, f"Không có suất {str(show_id).strip()}"
    if show[4] == 0:
        return False, f"Suất {show[0]} đã hết vé"
    if not isinstance(ticket_count, int) or ticket_count < 1 or ticket_count > show[4]:
        return False, f"Số vé phải từ 1 đến {show[4]}"

    show[4] -= ticket_count
    return True, f"Đã đặt vé suất {show[0]}, còn {show[4]} ghế"
