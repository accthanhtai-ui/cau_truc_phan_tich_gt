
"""Chương trình menu dòng lệnh hàng chờ pha chế The Coffee House. Chạy: python main.py"""
from hang_cho_pha import make_orders, add_order, insertion_view, serve, bench


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE - HÀNG CHỜ PHA CHẾ =====")
    print("1. Xem hàng chờ")
    print("2. Nhận đơn")
    print("3. Pha xong đơn sớm nhất")
    print("4. Đo hai cách xếp")
    print("5. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            if not orders:
                print("Không có đơn chờ")
            else:
                result = insertion_view(orders)

                for index, order in enumerate(result, start=1):
                    code, time_text, drink = order
                    print(f"{index}. {time_text} | {code} | {drink}")

        elif choice == "2":
            code = input("Nhập mã đơn: ")
            time_text = input("Nhập giờ đặt (HH:MM): ")
            drink = input("Nhập tên món: ")

            try:
                new_code = add_order(orders, code, time_text, drink)
                print(f"Đã nhận {new_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                order = serve(orders)
                code, time_text, drink = order
                print(f"Mời nhận {code}: {drink} (đặt lúc {time_text})")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | Insertion (ms) | Selection (ms) | bản chép (byte)")

            for size in (1000, 2000, 4000):
                result = bench(size)
                print(
                    f"{result[0]} | {result[1]} | "
                    f"{result[2]} | {result[3]}"
                )

        elif choice == "5":
            print(f"Còn {len(orders)} đơn chờ. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
