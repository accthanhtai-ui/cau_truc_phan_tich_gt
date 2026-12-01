"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng TGDĐ Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. Định dạng một nhân viên thành chuỗi."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Tìm mã không phân biệt hoa thường, bỏ khoảng trắng; không thấy trả None."""
    ma_can_tim = code.strip().upper()
    for nhan_vien in staff:
        if nhan_vien[0].upper() == ma_can_tim:
            return nhan_vien
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới; dữ liệu sai không làm thay đổi bảng."""
    nhan_vien = find_staff(staff, code)
    if nhan_vien is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    so_tien = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    nhan_vien[2] += so_tien
    return nhan_vien


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc và trả về nhân viên đã xóa."""
    nhan_vien = find_staff(staff, code)
    if nhan_vien is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    staff.remove(nhan_vien)
    return nhan_vien


def ranking(staff):
    """Trả về list mới xếp giảm dần; bằng nhau giữ thứ tự ban đầu."""
    return sorted(staff, key=lambda nhan_vien: nhan_vien[2], reverse=True)


def best_and_worst(staff):
    """Tìm đồng thời cao nhất và thấp nhất trong một lượt; bảng rỗng trả (None, None)."""
    if len(staff) == 0:
        return None, None

    cao_nhat = staff[0]
    thap_nhat = staff[0]

    for nhan_vien in staff[1:]:
        if nhan_vien[2] > cao_nhat[2]:
            cao_nhat = nhan_vien
        if nhan_vien[2] < thap_nhat[2]:
            thap_nhat = nhan_vien

    return cao_nhat, thap_nhat


def count_kpi(staff, threshold_text):
    """Đếm nhân viên có doanh số >= ngưỡng KPI."""
    nguong = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    dem = 0
    for nhan_vien in staff:
        if nhan_vien[2] >= nguong:
            dem += 1
    return dem


def average_sales(staff):
    """Trả doanh số trung bình; bảng rỗng trả None."""
    if len(staff) == 0:
        return None
    tong = 0
    for nhan_vien in staff:
        tong += nhan_vien[2]
    return tong / len(staff)
