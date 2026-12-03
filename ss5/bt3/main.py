"""Giao diện dòng lệnh J&T Waybill Check CLI."""
from van_don import clean, luhn_sum, is_valid_format, is_valid_code, make_code
from van_don import receive, invalid_codes, make_parcels


def kiem_tra_ma():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()
    if choice == "1":
        raw_code = input("Mã vận đơn: ")
        code = clean(raw_code)
        if not is_valid_format(code):
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
        elif is_valid_code(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif choice == "2":
        digits = clean(input("9 chữ số đầu: "))
        code = make_code(digits)
        if code is None:
            print("Lỗi: Phải nhập đúng 9 chữ số.")
        else:
            print(f"Mã đầy đủ: {code}")
    else:
        print("Lựa chọn không hợp lệ.")


def nhan_don(parcels):
    code = input("Mã vận đơn: ")
    recipient = input("Người nhận: ")
    _, message = receive(parcels, code, recipient)
    print(message)


def kiem_tra_lo():
    raw = input("Nhập các mã cách nhau bởi dấu phẩy: ")
    codes = raw.split(",") if raw.strip() else []
    bad = invalid_codes(codes)
    total = len(codes)
    print(f"Hợp lệ {total - len(bad)}/{total} mã.")
    if bad:
        print("Mã sai: " + ", ".join(bad))


def xem_don(parcels):
    if not parcels:
        print("Chưa có đơn nào được nhận.")
        return
    print("Danh sách đơn đã nhận:")
    def show(index):
        if index >= len(parcels):
            return
        item = parcels[index]
        print(f"{item['code']} - {item['recipient']}")
        show(index + 1)
    show(0)


def main():
    parcels = make_parcels()
    while True:
        print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
        print("1. Kiểm tra mã vận đơn")
        print("2. Nhận đơn")
        print("3. Kiểm tra lô mã của đối tác")
        print("4. Xem đơn đã nhận")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            kiem_tra_ma()
        elif choice == "2":
            nhan_don(parcels)
        elif choice == "3":
            kiem_tra_lo()
        elif choice == "4":
            xem_don(parcels)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
