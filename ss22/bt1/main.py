"""Giao diện dòng lệnh Nguyễn Kim Price Filter CLI."""
from loc_gia import (
    make_catalog, check_price, format_price, format_product,
    filter_range, filter_below, filter_from, suggest_budget, add_product
)


def show_products(products):
    for index, product in enumerate(products, 1):
        print(format_product(product, index))
    print(f"Có {len(products)} sản phẩm")


def main():
    catalog = make_catalog()
    while True:
        print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
        print("1. Xem danh mục")
        print("2. Lọc theo giá")
        print("3. Gợi ý theo ngân sách")
        print("4. Thêm sản phẩm")
        print("5. Thoát")
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_products(catalog)
        elif choice == "2":
            while True:
                print("1. Trong khoảng giá")
                print("2. Dưới mức giá")
                print("3. Từ mức giá trở lên")
                print("4. Quay lại")
                mode = input("Chọn cách lọc (1-4): ").strip()
                if mode == "4":
                    break
                if mode not in ("1", "2", "3"):
                    print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
                    continue
                try:
                    if mode == "1":
                        price_from = check_price(input("Giá từ: "))
                        price_to = check_price(input("Giá đến: "))
                        result = filter_range(catalog, price_from, price_to)
                    elif mode == "2":
                        price = check_price(input("Giá: "))
                        result = filter_below(catalog, price)
                    else:
                        price = check_price(input("Giá: "))
                        result = filter_from(catalog, price)
                    show_products(result)
                except ValueError as error:
                    print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                affordable, over_budget = suggest_budget(catalog, budget)
                if affordable is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print("Vừa túi tiền nhất: " + format_product(affordable, 1).split(". ", 1)[1])
                if over_budget is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print("Rẻ nhất vượt ngân sách: " + format_product(over_budget, 1).split(". ", 1)[1])
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                price = check_price(input("Giá sản phẩm: "))
                code = input("Mã sản phẩm: ").strip()
                name = input("Tên sản phẩm: ")
                position = add_product(catalog, price, code, name)
                print(f"Đã thêm {code} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Lựa chọn chức năng phải từ 1 đến 5")
        print()


if __name__ == "__main__":
    main()
