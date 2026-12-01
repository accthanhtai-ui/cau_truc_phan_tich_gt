"""Chương trình menu TGDĐ Sales Board CLI."""

from doanh_so import (
    make_staff, format_staff, add_sales, remove_staff, ranking,
    best_and_worst, count_kpi, average_sales
)


def xem_bang(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    lua_chon = input("Chọn cách xem: ").strip()

    if lua_chon == "1":
        danh_sach = staff
    elif lua_chon == "2":
        danh_sach = ranking(staff)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    for vi_tri, nhan_vien in enumerate(danh_sach, start=1):
        print(f"{vi_tri}. {format_staff(nhan_vien)}")


def cap_nhat(staff):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    lua_chon = input("Chọn cập nhật: ").strip()

    if lua_chon == "1":
        ma = input("Mã nhân viên: ").strip()
        so_tien = input("Doanh số đơn mới (triệu): ").strip()
        try:
            nhan_vien = add_sales(staff, ma, so_tien)
            print(f"Đã cập nhật: {format_staff(nhan_vien)}")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    elif lua_chon == "2":
        ma = input("Mã nhân viên cần xóa: ").strip()
        try:
            nhan_vien = remove_staff(staff, ma)
            print(f"Đã xóa {nhan_vien[0]} - {nhan_vien[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    else:
        print("Lựa chọn không hợp lệ.")


def xem_cao_thap(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return
    cao_nhat, thap_nhat = best_and_worst(staff)
    print(f"Cao nhất: {format_staff(cao_nhat)}")
    print(f"Thấp nhất: {format_staff(thap_nhat)}")


def thong_ke(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    lua_chon = input("Chọn thống kê: ").strip()

    if lua_chon == "1":
        nguong = input("Ngưỡng KPI (triệu): ").strip()
        try:
            so_nguoi = count_kpi(staff, nguong)
            print(f"Đạt KPI {nguong} triệu: {so_nguoi}/{len(staff)} nhân viên.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    elif lua_chon == "2":
        trung_binh = average_sales(staff)
        so_trung_binh = f"{trung_binh:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {so_trung_binh} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    staff = make_staff()

    while True:
        print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            xem_bang(staff)
        elif lua_chon == "2":
            cap_nhat(staff)
        elif lua_chon == "3":
            xem_cao_thap(staff)
        elif lua_chon == "4":
            thong_ke(staff)
        elif lua_chon == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
