"""Tinh gia sau giam cho gian hang Shopee."""


def discounted_price(price, percent):
    # Kiem tra phan tram giam truoc khi tinh gia.
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    # Tinh gia sau giam bang phep chia so nguyen.
    gia_sau_giam = price * (100 - percent) // 100

    # Lam tron xuong den hang nghin dong.
    gia_sau_giam = (gia_sau_giam // 1000) * 1000

    # Gia sau giam khong duoc thap hon 1.000 dong.
    if gia_sau_giam < 1000:
        gia_sau_giam = 1000

    return gia_sau_giam


def apply_discount_in_place(prices, percent):
    # Kiem tra truoc de khong sua mot nua danh sach neu percent sai.
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    # Sua truc tiep tung phan tu, khong tao list moi.
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)

    # Ham nay chi sua list cu, khong tra ve list moi.
    return None


def discounted_copy(prices, percent):
    # Kiem tra ca truong hop gian hang rong.
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    result = []

    # Tao list moi va giu nguyen thu tu cac san pham.
    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    # Kiem tra ca truong hop gian hang rong.
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    total = 0

    # Cong don tung gia, khong tao list moi.
    for price in prices:
        total = total + discounted_price(price, percent)

    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)

    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

    result = apply_discount_in_place(prices, 15)
    print("Áp dụng tại chỗ trả về:", result)
    print("Giá sau khi áp dụng:", prices)

    empty_prices = []
    print(
        "Gian hàng trống:",
        discounted_copy(empty_prices, 15),
        total_after_discount(empty_prices, 15)
    )

    try:
        discounted_price(259000, 95)
    except ValueError as error:
        print("Giảm 95%:", error)
