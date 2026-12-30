"""Giao diện dòng lệnh Be Peak Hours CLI."""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def hien_thi_menu():
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def doc_k(trips):
    """Đọc và kiểm tra số giờ của khung; lỗi không làm dừng chương trình."""
    du_lieu = input("Số giờ của khung: ")
    try:
        k = int(du_lieu)
    except ValueError:
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {len(trips)}")
        return None
    if not check_window(k, len(trips)):
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {len(trips)}")
        return None
    return k


def main():
    trips = make_trips()
    while True:
        hien_thi_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            for gio, so_chuyen in enumerate(trips):
                print(f"{gio}h: {so_chuyen} chuyến")
            print(f"Có {len(trips)} giờ")
        elif lua_chon == "2":
            k = doc_k(trips)
            if k is not None:
                gio, tong = busiest(trips, k)
                print(f"Đông nhất: {gio}h-{gio + k - 1}h, {tong} chuyến")
        elif lua_chon == "3":
            k = doc_k(trips)
            if k is not None:
                gio, tong = quietest(trips, k)
                print(f"Vắng nhất: {gio}h-{gio + k - 1}h, {tong} chuyến")
        elif lua_chon == "4":
            k = doc_k(trips)
            if k is not None:
                trung_binh = moving_average(trips, k)
                chuoi = " ".join(f"{gia_tri:.1f}" for gia_tri in trung_binh)
                print(f"Trung bình trượt {k} giờ ({len(trung_binh)} khung): {chuoi}")
        elif lua_chon == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lỗi: Chức năng phải là số nguyên từ 1 đến 5")


if __name__ == "__main__":
    main()
