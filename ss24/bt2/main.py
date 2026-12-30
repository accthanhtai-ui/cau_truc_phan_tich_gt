"""Giao diện dòng lệnh Ahamove Batch Import CLI."""
from nhap_lo import make_stock, normalize, first_duplicate, import_batch, find_code


def tao_menu():
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def doc_lo():
    """Đọc lô mã từ một dòng; giữ chuỗi gốc để thông báo lỗi chính xác."""
    dong = input("Các mã (cách nhau bởi dấu phẩy): ")
    if not dong.strip():
        raise ValueError("Lô không có mã nào")
    cac_ma_goc = dong.split(",")
    cac_ma = []
    for ma in cac_ma_goc:
        try:
            cac_ma.append(normalize(ma))
        except ValueError:
            raise ValueError(f"Mã đơn không hợp lệ: {ma}") from None
    return cac_ma


def main():
    stock = make_stock()
    known = set(stock)
    positions = {code: vi_tri for vi_tri, code in enumerate(stock, start=1)}

    while True:
        tao_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            for vi_tri, code in enumerate(stock, start=1):
                print(f"{vi_tri}. {code}")
            print(f"Có {len(stock)} mã")
        elif lua_chon == "2":
            try:
                cac_ma = doc_lo()
                ket_qua = first_duplicate(cac_ma)
                if ket_qua is None:
                    print(f"Lô {len(cac_ma)} mã: không có mã lặp")
                else:
                    vi_tri_lap, vi_tri_goc, code = ket_qua
                    print(f"Lô {len(cac_ma)} mã: mã thứ {vi_tri_lap} lặp lại mã thứ {vi_tri_goc} ({code})")
            except ValueError as loi:
                if str(loi) == "Lô không có mã nào":
                    print("Lỗi: Lô không có mã nào")
                else:
                    print(f"Lỗi: {loi}")
        elif lua_chon == "3":
            try:
                cac_ma = doc_lo()
                da_them, bi_bo = import_batch(stock, cac_ma, known, positions)
                print(f"Đã nhập {da_them} mã, bỏ {len(bi_bo)} mã trùng")
                if bi_bo:
                    print(f"Mã bị bỏ: {', '.join(bi_bo)}")
            except ValueError as loi:
                if str(loi) == "Lô không có mã nào":
                    print("Lỗi: Lô không có mã nào")
                else:
                    print(f"Lỗi: {loi}")
        elif lua_chon == "4":
            ma_goc = input("Mã cần tra: ")
            try:
                ma = normalize(ma_goc)
                vi_tri = find_code(ma, positions)
                if vi_tri is None:
                    print(f"Chưa có mã {ma}")
                else:
                    print(f"Mã {ma} ở vị trí {vi_tri}")
            except ValueError:
                print(f"Lỗi: Mã đơn không hợp lệ: {ma_goc}")
        elif lua_chon == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break
        else:
            print("Lỗi: Chức năng phải là số nguyên từ 1 đến 5")


if __name__ == "__main__":
    main()
