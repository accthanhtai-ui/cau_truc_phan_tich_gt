"""Các hàm nghiệp vụ cho Viettel Post Manifest CLI."""
import re


def make_offices():
    """Tạo ba bưu cục mẫu; mỗi bưu phẩm là tuple (giờ nhận, mã)."""
    return [
        ("Cầu Giấy", [
            ("07:10", "VP1001"),
            ("08:20", "VP1003"),
            ("11:00", "VP1004"),
        ]),
        ("Hà Đông", [
            ("07:10", "VP1002"),
            ("09:00", "VP1005"),
        ]),
        ("Long Biên", [
            ("08:00", "VP1006"),
            ("10:00", "VP1007"),
            ("11:30", "VP1008"),
        ]),
    ]


def check_time(time_text):
    """Kiểm tra HH:MM trong khoảng 06:00–21:00, bao gồm hai đầu."""
    if not isinstance(time_text, str) or not re.fullmatch(r"\d{2}:\d{2}", time_text):
        return False
    hour, minute = map(int, time_text.split(":"))
    total = hour * 60 + minute
    return 6 * 60 <= total <= 21 * 60 and minute < 60


def merge_two(left, right):
    """Trộn hai list đã tăng theo giờ; trả về (list_mới, số_so_sánh)."""
    merged = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        # <= giữ phần tử của danh sách bên trái trước nếu giờ bằng nhau.
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, comparisons


def merge_all(offices):
    """Trộn lần lượt từng bưu cục; không thay đổi các list đầu vào."""
    result = []
    total_comparisons = 0
    for office_name, parcels in offices:
        result, comparisons = merge_two(result, parcels)
        total_comparisons += comparisons
    return result, total_comparisons


def add_parcel(offices, office_number, code, time_text):
    """Thêm bưu phẩm; trả về (thành_công, thông_báo), theo đúng thứ tự kiểm lỗi."""
    office_count = len(offices)
    if not isinstance(office_number, int) or not 1 <= office_number <= office_count:
        return False, f"Bưu cục phải từ 1 đến {office_count}"

    normalized_code = str(code).strip().upper()
    if not re.fullmatch(r"VP\d{4}", normalized_code):
        return False, "Mã bưu phẩm phải có dạng VP và 4 chữ số"

    all_codes = {
        parcel[1].upper()
        for office_name, parcels in offices
        for parcel in parcels
    }
    if normalized_code in all_codes:
        return False, f"Mã bưu phẩm đã có: {normalized_code}"

    if not check_time(time_text):
        return False, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"

    parcels = offices[office_number - 1][1]
    if parcels and time_text < parcels[-1][0]:
        return False, (
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục "
            f"({parcels[-1][0]})"
        )

    parcels.append((time_text, normalized_code))
    return True, f"Đã nhận {normalized_code} tại bưu cục {offices[office_number - 1][0]}"


def filter_time_range(manifest, start_time, end_time):
    """Lọc bảng kê theo khoảng giờ đóng; trả về list mới."""
    if start_time > end_time:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")
    return [parcel for parcel in manifest if start_time <= parcel[0] <= end_time]
