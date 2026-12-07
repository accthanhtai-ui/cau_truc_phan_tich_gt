"""Các thao tác xử lý danh sách đơn Pharmacity."""


def make_orders():
    """Tạo 9 đơn mẫu; PC1003 có 3 bản liền nhau, PC1005 có 2 bản liền nhau."""
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 85000],
        ["PC1003", "MOI", 99000],
        ["PC1003", "MOI", 99000],
        ["PC1003", "MOI", 99000],
        ["PC1004", "MOI", 150000],
        ["PC1005", "MOI", 200000],
        ["PC1005", "MOI", 200000],
        ["PC1006", "HUY", 50000],
    ]


def check_code(ma_don):
    """Kiểm tra mã đơn dạng PC và đúng 4 chữ số."""
    return (
        isinstance(ma_don, str)
        and len(ma_don) == 6
        and ma_don[:2] == "PC"
        and ma_don[2:].isdigit()
    )


def compact(orders):
    """Giữ các đơn MOI theo thứ tự, dồn về đầu và cắt phần đuôi."""
    ghi = 0
    so_lan_gan = 0
    for doc in range(len(orders)):
        if orders[doc][1] == "MOI":
            orders[ghi] = orders[doc]
            so_lan_gan += 1
            ghi += 1
    so_bo = len(orders) - ghi
    del orders[ghi:]
    return so_bo, so_lan_gan


def drop_cancelled(orders):
    """Bỏ tất cả đơn HUY tại chỗ, giữ nguyên thứ tự các đơn còn lại."""
    so_bo, _ = compact(orders)
    return so_bo


def merge_duplicates(orders):
    """Gộp các đơn trùng nằm liền nhau, giữ đơn đầu của mỗi nhóm."""
    if not orders:
        return 0
    ghi = 1
    so_bo = 0
    for doc in range(1, len(orders)):
        if orders[doc] != orders[ghi - 1]:
            orders[ghi] = orders[doc]
            ghi += 1
        else:
            so_bo += 1
    del orders[ghi:]
    return so_bo


def reverse_in_place(orders):
    """Đảo danh sách bằng hai chỉ số, không tạo danh sách mới."""
    trai = 0
    phai = len(orders) - 1
    while trai < phai:
        orders[trai], orders[phai] = orders[phai], orders[trai]
        trai += 1
        phai -= 1


def add_order(orders, ma_don, so_tien):
    """Thêm đơn mới nếu dữ liệu hợp lệ; trả về (thành_công, thông_báo)."""
    ma_don = ma_don.strip().upper()
    if not check_code(ma_don):
        return False, "Lỗi: Mã đơn phải có dạng PC và 4 chữ số."
    if not isinstance(so_tien, int) or isinstance(so_tien, bool) or so_tien <= 0:
        return False, "Lỗi: Số tiền phải là số nguyên dương."
    orders.append([ma_don, "MOI", so_tien])
    return True, "Đã nhận đơn."


def cancel_order(orders, ma_don):
    """Chuyển mọi đơn cùng mã đang MOI thành HUY."""
    ma_don = ma_don.strip().upper()
    if not check_code(ma_don):
        return 0, "Lỗi: Mã đơn phải có dạng PC và 4 chữ số."
    dem = 0
    for don in orders:
        if don[0] == ma_don and don[1] == "MOI":
            don[1] = "HUY"
            dem += 1
    if dem == 0:
        return 0, "Lỗi: Không tìm thấy đơn đang MOI."
    return dem, f"Đã hủy {dem} đơn."
