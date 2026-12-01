"""Xem lịch sử đơn hàng theo trang trong ứng dụng Shopee."""


def total_pages(n_orders, size):
    # Tính số trang, kể cả khi trang cuối chưa đủ số đơn.
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    # orders được lưu từ đơn cũ đến đơn mới.
    # Trả về các đơn của trang page, đơn mới nhất đứng trước.
    if page < 1 or size <= 0:
        return []

    n_orders = len(orders)
    start = (page - 1) * size

    if start >= n_orders:
        return []

    result = []
    so_don_can_lay = min(size, n_orders - start)

    for i in range(so_don_can_lay):
        vi_tri = n_orders - 1 - start - i
        result.append(orders[vi_tri])

    return result

if __name__ == "__main__":
    orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
    print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
    print("Trang 1:", get_page(orders, 1, 3))
    print("Trang 2:", get_page(orders, 2, 3))
    print("Trang 3:", get_page(orders, 3, 3))
    print("Trang 0:", get_page(orders, 0, 3))
    print("Trang 4:", get_page(orders, 4, 3))
    print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))
