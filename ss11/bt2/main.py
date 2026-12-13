"""Giao diện dòng lệnh Jollibee Kitchen Display CLI."""
from man_hinh_bep import make_board, add_order, finish_order, measure_methods


def show_menu():
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    board = make_board()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for code, dish in board.orders:
                print(f"{code} | {dish}")
            print(f"Đang hiện {len(board.orders)}/6 đơn")

        elif choice == "2":
            dish = input("Món: ")
            code, removed, error = add_order(board, dish)
            if error:
                print(error)
            else:
                print(f"Đã thêm {code}: {dish.strip()}.")
                if removed is not None:
                    print(f"{removed[0]} rời màn hình.")

        elif choice == "3":
            code = input("Mã đơn cần hoàn thành: ")
            if finish_order(board, code):
                print(f"Đã bỏ đơn {code.strip().upper()}.")
            else:
                print("Không tìm thấy mã đơn trên màn hình.")

        elif choice == "4":
            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
            for n, del_time, slice_time, deque_time in measure_methods():
                print(f"{n} | {del_time:.1f} | {slice_time:.1f} | {deque_time:.1f}")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
