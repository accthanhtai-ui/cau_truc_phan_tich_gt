"""Kiem tra 5 nhom yeu cau cua bai giam gia."""

from giam_gia import (
    discounted_price,
    apply_discount_in_place,
    discounted_copy,
    total_after_discount
)


def kiem_tra_dung(dieu_kien, ten):
    if dieu_kien:
        print("ĐẠT |", ten)
        return True

    print("CHƯA ĐẠT |", ten)
    return False


def phan_tram_sai(ham, du_lieu, percent):
    try:
        ham(du_lieu, percent)
    except ValueError as error:
        return str(error) == "Phần trăm giảm phải từ 1 đến 90."
    return False


so_muc_dat = 0

# 1. Tinh gia, lam tron xuong va ap dung gia san.
kq_1 = (
    discounted_price(259000, 15) == 220000
    and discounted_price(99000, 15) == 84000
    and discounted_price(1500, 15) == 1000
)
if kiem_tra_dung(kq_1, "tinh gia, lam tron xuong va gia san"):
    so_muc_dat += 1

# 2. Xem truoc tao list moi, dung thu tu va khong doi list goc.
prices_goc = [259000, 99000, 1490000, 1500]
prices_ban_dau = prices_goc.copy()
preview = discounted_copy(prices_goc, 15)
kq_2 = (
    preview == [220000, 84000, 1266000, 1000]
    and prices_goc == prices_ban_dau
    and preview is not prices_goc
)
if kiem_tra_dung(kq_2, "xem truoc tao list moi va giu nguyen gia goc"):
    so_muc_dat += 1

# 3. Ap dung sua dung list cu va tra ve None.
prices_sua = [259000, 99000, 1490000, 1500]
id_ban_dau = id(prices_sua)
ket_qua_ap_dung = apply_discount_in_place(prices_sua, 15)
kq_3 = (
    prices_sua == [220000, 84000, 1266000, 1000]
    and id(prices_sua) == id_ban_dau
    and ket_qua_ap_dung is None
)
if kiem_tra_dung(kq_3, "ap dung tai cho va tra ve None"):
    so_muc_dat += 1

# 4. Tinh tong va xu ly gian hang rong.
kq_4 = (
    total_after_discount([259000, 99000, 1490000, 1500], 15) == 1571000
    and discounted_copy([], 15) == []
    and total_after_discount([], 15) == 0
    and apply_discount_in_place([], 15) is None
)
if kiem_tra_dung(kq_4, "tinh tong va xu ly gian hang rong"):
    so_muc_dat += 1

# 5. Phan tram sai phai bao loi; ap dung sai khong duoc sua nua list.
prices_loi = [10000, 20000, 30000]
prices_truoc_loi = prices_loi.copy()
kq_5 = (
    phan_tram_sai(discounted_price, 10000, 95)
    and phan_tram_sai(discounted_copy, [10000], 0)
)
try:
    apply_discount_in_place(prices_loi, 95)
except ValueError as error:
    kq_5 = (
        kq_5
        and str(error) == "Phần trăm giảm phải từ 1 đến 90."
        and prices_loi == prices_truoc_loi
    )
else:
    kq_5 = False

if kiem_tra_dung(kq_5, "phan tram khong hop le va khong sua mot nua list"):
    so_muc_dat += 1

print("\nKết quả: {}/5 mục đạt".format(so_muc_dat))

if so_muc_dat != 5:
    raise SystemExit(1)
