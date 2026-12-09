"""Chương trình menu CellphoneS Pre-order CLI."""

from dat_coc import PreorderList, make_list, to_text, is_valid_code


def nhap_so_nguyen(thong_bao):
    """Nhập số nguyên; trả về None nếu dữ liệu không hợp lệ."""
    try:
        return int(input(thong_bao))
    except ValueError:
        return None


def main():
    danh_sach = PreorderList(make_list())

    while True:
        print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
        print("1. Xem danh sách")
        print("2. Khách đặt cọc")
        print("3. Chèn khách ưu tiên")
        print("4. Hủy suất theo vị trí")
        print("5. Thoát")
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")
            cach_xem = input("Chọn cách xem: ").strip()
            if cach_xem == "1":
                print(to_text(danh_sach.head))
                print(f"Tổng: {danh_sach.count()} khách")
            elif cach_xem == "2":
                vi_tri = nhap_so_nguyen("Từ vị trí: ")
                if vi_tri is None or vi_tri < 1 or vi_tri > danh_sach.count():
                    print(f"Vị trí không hợp lệ. Vui lòng nhập từ 1 đến {danh_sach.count()}.")
                else:
                    for so_thu_tu, ma_khach in danh_sach.page(vi_tri):
                        print(f"{so_thu_tu}. {ma_khach}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif chon == "2":
            ma_khach = input("Mã khách: ").strip().upper()
            if not is_valid_code(ma_khach):
                print("Mã khách không hợp lệ.")
            elif danh_sach.contains(ma_khach):
                print("Mã khách đã tồn tại.")
            else:
                danh_sach.append(ma_khach)
                print(f"Đã nhận cọc của {ma_khach}, vị trí {danh_sach.count()}.")

        elif chon == "3":
            ma_khach = input("Mã khách: ").strip().upper()
            if not is_valid_code(ma_khach):
                print("Mã khách không hợp lệ.")
            elif danh_sach.contains(ma_khach):
                print("Mã khách đã tồn tại.")
            else:
                vi_tri = nhap_so_nguyen("Vị trí muốn chèn: ")
                if vi_tri is None or vi_tri < 1 or vi_tri > danh_sach.count() + 1:
                    print(f"Vị trí không hợp lệ. Vui lòng nhập từ 1 đến {danh_sach.count() + 1}.")
                else:
                    danh_sach.insert_at(vi_tri, ma_khach)
                    print(f"Đã chèn {ma_khach} vào vị trí {vi_tri}.")

        elif chon == "4":
            if danh_sach.head is None:
                print("Danh sách đặt cọc đang trống.")
            else:
                vi_tri = nhap_so_nguyen("Vị trí cần hủy: ")
                if vi_tri is None or vi_tri < 1 or vi_tri > danh_sach.count():
                    print(f"Vị trí không hợp lệ. Vui lòng nhập từ 1 đến {danh_sach.count()}.")
                else:
                    ma_khach = danh_sach.remove_at(vi_tri)
                    print(f"Đã hủy suất của {ma_khach} tại vị trí {vi_tri}.")

        elif chon == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
        print()


if __name__ == "__main__":
    main()
