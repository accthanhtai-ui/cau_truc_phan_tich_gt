"""Giao diện dòng lệnh Sapo Print Template CLI."""
from mau_in import make_templates, check_template, add_template, clean


def show_menu():
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            for index, template in enumerate(templates, start=1):
                print(f"{index}. {template}")

        elif choice == "2":
            template = clean(input("Mẫu in: "))
            success, message = add_template(templates, template)
            print(message)

        elif choice == "3":
            print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
            mode = input("Chọn cách kiểm tra: ").strip()
            if mode not in ("1", "2"):
                print("Lựa chọn không hợp lệ")
                continue
            template = clean(input("Mẫu in: "))
            valid, message = check_template(template)
            if mode == "1":
                print("Hợp lệ" if valid else "Không hợp lệ")
            else:
                print(message)

        elif choice == "4":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
