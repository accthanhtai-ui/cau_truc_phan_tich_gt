"""Giao diện dòng lệnh Viettel Post Manifest CLI."""
from bang_ke import make_offices, merge_all, add_parcel, filter_time_range, check_time


def print_main_menu():
    print("\n===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def print_manifest(manifest):
    for index, (time_text, code) in enumerate(manifest, start=1):
        print(f"{index}. {time_text} | {code}")


def main():
    offices = make_offices()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, (name, parcels) in enumerate(offices, start=1):
                print(f"{index}. {name}: {len(parcels)} bưu phẩm")

        elif choice == "2":
            office_text = input("Bưu cục số: ").strip()
            code = input("Mã bưu phẩm: ").strip()
            time_text = input("Giờ nhận (HH:MM): ").strip()
            try:
                office_number = int(office_text)
            except ValueError:
                office_number = 0
            success, message = add_parcel(offices, office_number, code, time_text)
            print(message if success else f"Lỗi: {message}")

        elif choice == "3":
            manifest, comparisons = merge_all(offices)
            print_manifest(manifest)
            print(f"Tổng {len(manifest)} bưu phẩm, {comparisons} phép so sánh")

        elif choice == "4":
            start_time = input("Giờ bắt đầu (HH:MM): ").strip()
            end_time = input("Giờ kết thúc (HH:MM): ").strip()
            if not check_time(start_time) or not check_time(end_time):
                print("Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
            elif start_time > end_time:
                print("Lỗi: khung giờ ngược: Giờ bắt đầu không được muộn hơn giờ kết thúc")
            else:
                manifest, comparisons = merge_all(offices)
                selected = filter_time_range(manifest, start_time, end_time)
                if selected:
                    print_manifest(selected)
                else:
                    print("Không có bưu phẩm trong khung giờ này")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Chức năng phải là 1, 2, 3, 4 hoặc 5")


if __name__ == "__main__":
    main()
