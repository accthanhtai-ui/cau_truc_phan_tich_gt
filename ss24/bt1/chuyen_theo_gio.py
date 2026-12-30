"""Các hàm xử lý số chuyến theo giờ cho Be Peak Hours CLI."""


def make_trips():
    """Tạo dữ liệu mẫu từ giờ 0 đến giờ 23."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260,
            340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(k, n):
    """Kiểm tra khung k giờ có hợp lệ với n giờ dữ liệu hay không."""
    return isinstance(k, int) and not isinstance(k, bool) and 1 <= k <= n


def window_sums(trips, k):
    """Trả về tổng của mọi cửa sổ k giờ bằng kỹ thuật cửa sổ trượt."""
    n = len(trips)
    if not check_window(k, n):
        return []

    tong = sum(trips[:k])
    ket_qua = [tong]

    for i in range(k, n):
        tong += trips[i]
        tong -= trips[i - k]
        ket_qua.append(tong)

    return ket_qua


def busiest(trips, k):
    """Trả về (giờ_bắt_đầu, tổng_chuyến) của khung đông nhất."""
    cac_tong = window_sums(trips, k)
    if not cac_tong:
        return None

    vi_tri_tot_nhat = 0
    tong_tot_nhat = cac_tong[0]
    for i in range(1, len(cac_tong)):
        # Dùng > để khi bằng nhau vẫn giữ khung xuất hiện sớm hơn.
        if cac_tong[i] > tong_tot_nhat:
            tong_tot_nhat = cac_tong[i]
            vi_tri_tot_nhat = i

    return vi_tri_tot_nhat, tong_tot_nhat


def quietest(trips, k):
    """Trả về (giờ_bắt_đầu, tổng_chuyến) của khung vắng nhất."""
    cac_tong = window_sums(trips, k)
    if not cac_tong:
        return None

    vi_tri_tot_nhat = 0
    tong_tot_nhat = cac_tong[0]
    for i in range(1, len(cac_tong)):
        # Dùng < để giữ khung vắng nhất xuất hiện sớm hơn khi bằng nhau.
        if cac_tong[i] < tong_tot_nhat:
            tong_tot_nhat = cac_tong[i]
            vi_tri_tot_nhat = i

    return vi_tri_tot_nhat, tong_tot_nhat


def moving_average(trips, k):
    """Trả về trung bình của từng cửa sổ k giờ, làm tròn 1 chữ số."""
    cac_tong = window_sums(trips, k)
    if not cac_tong:
        return []
    return [round(tong / k, 1) for tong in cac_tong]
