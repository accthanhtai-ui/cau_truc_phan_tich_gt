"""Chương trình menu Viettel Tower Access Log CLI."""

from quet_the import (
    make_logs, format_time, latest_logs, add_log,
    count_card, busiest_hour, benchmark
)


def xem_gan_nhat(logs):
    if not logs:
        print("Chưa có lượt quẹt nào.")
        return

    so_luot = input("Số lượt cần xem: ").strip()
    try:
        danh_sach = latest_logs(logs, so_luot)
        for vi_tri, log in enumerate(danh_sach, start=1):
            print(f"{vi_tri}. {format_time(log[1])} | {log[0]}")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def ghi_luot_moi(logs):
    ma_the = input("Mã thẻ: ").strip()
    gio_quet = input("Giờ quẹt (HH:MM): ").strip()
    try:
        log_moi = add_log(logs, ma_the, gio_quet)
        print(f"Đã ghi: {format_time(log_moi[1])} | {log_moi[0]}")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def tra_cuu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    lua_chon = input("Chọn tra cứu: ").strip()

    if lua_chon == "1":
        ma_the = input("Mã thẻ: ").strip()
        try:
            ma_the = ma_the.upper()
            so_luot = count_card(logs, ma_the)
            print(f"Thẻ {ma_the} quẹt {so_luot} lượt.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    elif lua_chon == "2":
        if not logs:
            print("Chưa có lượt quẹt nào.")
            return
        gio, so_luot = busiest_hour(logs)
        print(f"Giờ đông nhất: {gio:02d}:00-{gio:02d}:59 với {so_luot} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def do_hieu_nang():
    ket_qua = benchmark()
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    for n, tg_dem, ti_le_dem, tg_gio, ti_le_gio in ket_qua:
        cot_dem = f"{tg_dem:.2f}"
        cot_gio = f"{tg_gio:.2f}"
        if ti_le_dem is not None:
            cot_dem += f" (x{ti_le_dem:.1f})"
            cot_gio += f" (x{ti_le_gio:.1f})"
        print(f"{n} | {cot_dem} | {cot_gio}")


def main():
    logs = make_logs()

    while True:
        print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
        print("1. Xem các lượt quẹt gần nhất")
        print("2. Ghi lượt quẹt mới")
        print("3. Tra cứu")
        print("4. Đo hiệu năng")
        print("5. Thoát")

        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            xem_gan_nhat(logs)
        elif lua_chon == "2":
            ghi_luot_moi(logs)
        elif lua_chon == "3":
            tra_cuu(logs)
        elif lua_chon == "4":
            do_hieu_nang()
        elif lua_chon == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
