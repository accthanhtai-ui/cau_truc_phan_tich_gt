
"""Chương trình menu dòng lệnh giỏ hàng Hasaki."""

from gio_hang import (
    add_item,
    remove_item,
    merge_lines,
    memory_report
)

SIZES = (1000, 10000, 100000)


def show_menu():
    """In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Vòng lặp menu chính."""

    # Khởi tạo giỏ hàng ban đầu
    cart = {
        "SRM0101": 2,
        "TONER22": 1
    }

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                # Chức năng 1: Xem giỏ hàng
                if not cart:
                    print("Giỏ hàng trống.")
                else:
                    result = ", ".join(
                        f"{sku} x{quantity}"
                        for sku, quantity in cart.items()
                    )
                    print(result)

            elif choice == "2":
                # Chức năng 2: Thêm sản phẩm
                item_text = input("Sản phẩm: ")

                sku, quantity = add_item(cart, item_text)

                print(f"Giỏ có {sku} x{quantity}.")

            elif choice == "3":
                # Chức năng 3: Bỏ sản phẩm
                sku_text = input("SKU cần bỏ: ")

                remove_item(cart, sku_text)

                print("Đã bỏ 1 sản phẩm.")

            elif choice == "4":
                # Chức năng 4: Dán nhiều dòng từ bảng tính
                pasted = input("Các sản phẩm: ")

                count = merge_lines(cart, pasted)

                print(
                    f"Đã gộp {count} dòng. "
                    f"Giỏ có {len(cart)} sản phẩm."
                )

            elif choice == "5":
                # Chức năng 5: Đo bộ nhớ
                print("n | list (byte) | set (byte) | dict (byte)")

                results = memory_report(SIZES)

                for n, list_size, set_size, dict_size in results:
                    print(
                        f"{n} | {list_size} | "
                        f"{set_size} | {dict_size}"
                    )

            elif choice == "6":
                # Chức năng 6: Thoát
                print("Đã lưu giỏ hàng. Tạm biệt!")
                break

            else:
                # Lựa chọn menu không hợp lệ
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 6."
                )

        except ValueError as error:
            # Bắt lỗi dữ liệu, không làm dừng chương trình
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
