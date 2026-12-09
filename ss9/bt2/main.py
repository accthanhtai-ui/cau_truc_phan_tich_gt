"""Chương trình menu Galaxy Play Watch History CLI."""

from lich_su_xem import WatchHistory, make_history, to_text, is_valid_title


def main():
    lich_su = WatchHistory(make_history())

    while True:
        print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
        print("1. Xem lịch sử")
        print("2. Xem một phim")
        print("3. Xóa mục vừa xem")
        print("4. Nhập mục cũ từ thiết bị khác")
        print("5. Thoát")
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            print("1. Mới nhất trước  2. Cũ nhất trước")
            thu_tu = input("Chọn thứ tự: ").strip()
            if thu_tu == "1":
                print(lich_su.to_text_backward())
                print(f"{lich_su.size} mục")
            elif thu_tu == "2":
                print(to_text(lich_su.head))
                print(f"{lich_su.size} mục")
            else:
                print("Lựa chọn không hợp lệ.")

        elif chon == "2":
            ten_phim = input("Tên phim: ").strip()
            if not is_valid_title(ten_phim):
                print("Tên phim không hợp lệ.")
            else:
                lich_su.add_watched(ten_phim)
                print(f"Đã ghi {ten_phim} vào lịch sử.")

        elif chon == "3":
            try:
                ten_phim = lich_su.remove_last()
                print(f"Đã xóa mục vừa xem: {ten_phim}.")
            except IndexError:
                print("Lỗi: Lịch sử xem đang trống")

        elif chon == "4":
            ten_phim = input("Tên mục cũ: ").strip()
            if not is_valid_title(ten_phim):
                print("Tên phim không hợp lệ.")
            elif lich_su.size >= lich_su.LIMIT:
                print("Lịch sử đã đủ 6 mục, không thể nhập thêm.")
            else:
                lich_su.add_first(ten_phim)
                print(f"Đã nhập {ten_phim} vào đầu lịch sử.")

        elif chon == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
        print()


if __name__ == "__main__":
    main()
