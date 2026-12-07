"""Giao diện dòng lệnh Pharmacity Order Cleanup CLI."""
from don_thuoc import (
    make_orders, add_order, cancel_order, drop_cancelled,
    merge_duplicates, reverse_in_place
)


def hien_thi(orders):
    if not orders:
        print("Danh sách đơn đang trống.")
        return
    for i, don in enumerate(orders, 1):
        print(f"{i}. {don[0]} - {don[1]} - {don[2]} đồng")


def nhap_so_nguyen(thong_bao):
    try:
        return int(input(thong_bao))
    except ValueError:
        return None


def main():
    orders = make_orders()
    while True:
        print("\n===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
        print("1. Xem danh sách đơn")
        print("2. Nhận đơn")
        print("3. Hủy đơn")
        print("4. Dọn danh sách")
        print("5. Thoát")
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            hien_thi(orders)
        elif chon == "2":
            ma_don = input("Mã đơn: ")
            tien = nhap_so_nguyen("Số tiền: ")
            if tien is None:
                print("Lỗi: Số tiền phải là số nguyên dương.")
            else:
                _, thong_bao = add_order(orders, ma_don, tien)
                print(thong_bao)
        elif chon == "3":
            ma_don = input("Mã đơn: ")
            _, thong_bao = cancel_order(orders, ma_don)
            print(thong_bao)
        elif chon == "4":
            print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
            thao_tac = input("Chọn thao tác: ").strip()
            if thao_tac == "1":
                so_bo = drop_cancelled(orders)
                print(f"Đã bỏ {so_bo} đơn hủy. Còn {len(orders)} đơn.")
            elif thao_tac == "2":
                so_bo = merge_duplicates(orders)
                print(f"Đã gộp {so_bo} đơn trùng. Còn {len(orders)} đơn.")
            elif thao_tac == "3":
                reverse_in_place(orders)
                print("Đã đảo thứ tự danh sách.")
            else:
                print("Lỗi: Thao tác dọn danh sách không hợp lệ.")
        elif chon == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5.")


if __name__ == "__main__":
    main()
