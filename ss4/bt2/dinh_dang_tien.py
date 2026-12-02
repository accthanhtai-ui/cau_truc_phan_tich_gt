def format_money(amount):
    # Xử lý dấu âm trước khi chia nhóm để dấu '-' luôn nằm ở đầu chuỗi.
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số có tối đa 3 chữ số không cần dấu phân cách.
    if amount < 1000:
        return str(amount)

    # Phần ghép: định dạng phần đầu, thêm dấu chấm và nhóm cuối đủ 3 chữ số.
    phan_dau = format_money(amount // 1000)
    ba_chu_so_cuoi = str(amount % 1000).zfill(3)
    return phan_dau + "." + ba_chu_so_cuoi


def receipt_line(name, amount):
    ten_sach = " ".join(name.split())
    if ten_sach == "":
        ten_sach = "Không rõ người nhận"
    return "Chuyển tiền cho " + ten_sach + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005,
                   2500000000, -1500000):
        print(format_money(amount))
    print(receipt_line("  Nguyễn   Văn An  ", 1005000))
    print(receipt_line("   ", 20000))
