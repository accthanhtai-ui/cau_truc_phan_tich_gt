"""Các thao tác mảng tại chỗ cho lộ trình Ahamove."""


def make_route():
    """Tạo lộ trình 5 điểm mẫu."""
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền",
    ]


def check_name(ten):
    """Kiểm tra tên điểm dừng là chuỗi không rỗng."""
    return isinstance(ten, str) and ten.strip() != ""


def insert_stop(route, vi_tri, ten):
    """Chèn tại vị trí 1-based; trả về số điểm đã dịch."""
    if not isinstance(vi_tri, int) or isinstance(vi_tri, bool):
        return False, 0, "Lỗi: Vị trí phải là số nguyên."
    if vi_tri < 1 or vi_tri > len(route) + 1:
        return False, 0, f"Lỗi: Vị trí phải từ 1 đến {len(route) + 1}"
    if not check_name(ten):
        return False, 0, "Lỗi: Tên điểm dừng không được để trống."
    chi_so = vi_tri - 1
    route.append("")
    for i in range(len(route) - 1, chi_so, -1):
        route[i] = route[i - 1]
    route[chi_so] = ten.strip()
    return True, len(route) - chi_so - 1, f"Đã chèn vào vị trí {vi_tri} (dịch {len(route) - chi_so - 1} điểm)."


def remove_stop(route, vi_tri):
    """Xóa tại vị trí 1-based; trả về tên điểm và số điểm đã dịch."""
    if not isinstance(vi_tri, int) or isinstance(vi_tri, bool):
        return False, "", 0, "Lỗi: Vị trí phải là số nguyên."
    if vi_tri < 1 or vi_tri > len(route):
        return False, "", 0, f"Lỗi: Vị trí phải từ 1 đến {len(route)}"
    chi_so = vi_tri - 1
    ten = route[chi_so]
    for i in range(chi_so, len(route) - 1):
        route[i] = route[i + 1]
    route.pop()
    so_dich = len(route) - chi_so
    return True, ten, so_dich, f"Đã xóa {ten} (dịch {so_dich} điểm)."


def reverse_range(route, trai, phai):
    """Đảo đoạn [trai, phai] theo chỉ số 0-based; trả số lần đổi chỗ."""
    doi_cho = 0
    while trai < phai:
        route[trai], route[phai] = route[phai], route[trai]
        doi_cho += 1
        trai += 1
        phai -= 1
    return doi_cho


def reverse_route(route):
    """Đảo toàn bộ lộ trình tại chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Đưa điểm thứ k lên đầu bằng ba lần đảo đoạn; k tính từ 1."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(route):
        return False, 0, "Lỗi: Vị trí bắt đầu phải từ 1 đến số điểm hiện có."
    if k == 1 or not route:
        return True, 0, "Đã xoay lộ trình."
    n = len(route)
    doi_cho = reverse_range(route, 0, k - 2)
    doi_cho += reverse_range(route, k - 1, n - 1)
    doi_cho += reverse_range(route, 0, n - 1)
    return True, doi_cho, "Đã xoay lộ trình."
