"""Giao diện dòng lệnh ZaloPay Wallet History CLI."""
from vi_dien_tu import (
    RECURSION_SAFE, make_txs, make_big_txs, balance, add_tx,
    benchmark, recursion_fails,
)


def dinh_dang_tien(amount):
    return f"{amount:,}".replace(",", ".")


def xem_so_du(txs):
    amount, method, count, largest = balance(txs)
    print(f"Số dư: {dinh_dang_tien(amount)}đ (tính bằng {method}, {count} giao dịch)")
    if count <= RECURSION_SAFE:
        if largest is None:
            print("Khoản chi lớn nhất: Không có")
        else:
            print(f"Khoản chi lớn nhất: {largest[0]} {dinh_dang_tien(largest[2])}đ")


def nap_hoac_chi(txs):
    tx_type = input("Loại (NAP/CHI): ")
    raw_amount = input("Số tiền (đồng): ").strip()
    try:
        amount = int(raw_amount)
    except ValueError:
        print("Lỗi: Số tiền phải là số nguyên dương")
        return
    _, message = add_tx(txs, tx_type, amount)
    print(message)


def nap_lich_su_dai(txs):
    count = 20000
    txs.extend(make_big_txs(count))
    print(f"Đã nạp thêm {count:,} giao dịch giả lập.".replace(",", "."))


def do_hieu_nang():
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for n, rec_ms, loop_ms in benchmark():
        print(f"{n} | {rec_ms:.3f} | {loop_ms:.3f}")
    status = "gặp RecursionError" if recursion_fails(5000) else "không gặp RecursionError"
    print(f"Đệ quy với 5000 giao dịch: {status}")


def main():
    txs = make_txs()
    while True:
        print("===== ZALOPAY - LỊCH SỬ VÍ =====")
        print("1. Xem số dư và khoản chi lớn nhất")
        print("2. Nạp hoặc chi")
        print("3. Nạp lịch sử dài (giả lập)")
        print("4. Đo đệ quy và vòng lặp")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            xem_so_du(txs)
        elif choice == "2":
            nap_hoac_chi(txs)
        elif choice == "3":
            nap_lich_su_dai(txs)
        elif choice == "4":
            do_hieu_nang()
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
