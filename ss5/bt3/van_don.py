"""Các hàm xử lý mã vận đơn J&T Express."""


def clean(text):
    """Chuẩn hóa mã: bỏ khoảng trắng, dấu gạch ngang và chuyển thành chữ hoa."""
    if text == "":
        return ""
    ky_tu = text[0]
    phan_con_lai = clean(text[1:])
    if ky_tu == " " or ky_tu == "-":
        return phan_con_lai
    return ky_tu.upper() + phan_con_lai


def luhn_sum(digits, double_first=False):
    """Tính tổng Luhn từ phải sang trái bằng đệ quy."""
    if digits == "":
        return 0
    chu_so = int(digits[-1])
    if double_first:
        chu_so *= 2
        if chu_so > 9:
            chu_so -= 9
    return chu_so + luhn_sum(digits[:-1], not double_first)


def is_valid_format(code):
    """Kiểm tra mã sau chuẩn hóa có đúng JT và 10 chữ số hay không."""
    code = clean(code)
    if len(code) != 12 or code[:2] != "JT":
        return False
    return code[2:].isdigit()


def is_valid_code(code):
    """Mã đúng định dạng và có tổng Luhn chia hết cho 10."""
    code = clean(code)
    return is_valid_format(code) and luhn_sum(code[2:], False) % 10 == 0


def make_code(first_nine):
    """Tạo mã đầy đủ từ JT và 9 chữ số đầu; trả None nếu đầu vào sai."""
    digits = clean(first_nine)
    if len(digits) != 9 or not digits.isdigit():
        return None
    # Tìm chữ số kiểm tra bằng đệ quy, không dùng vòng lặp.
    def find_check_digit(check_digit):
        if check_digit > 9:
            return None
        candidate = digits + str(check_digit)
        if luhn_sum(candidate, False) % 10 == 0:
            return "JT" + candidate
        return find_check_digit(check_digit + 1)

    return find_check_digit(0)


def receive(parcels, code, recipient):
    """Nhận đơn. Trả về (thành công, thông báo).

    Lỗi: Mã vận đơn phải gồm JT và 10 chữ số
    Lỗi: Mã vận đơn sai chữ số kiểm tra
    Lỗi: Mã vận đơn đã được nhận
    Lỗi: Vui lòng nhập tên người nhận
    """
    code = clean(code)
    recipient = recipient.strip()
    if not is_valid_format(code):
        return False, "Lỗi: Mã vận đơn phải gồm JT và 10 chữ số"
    if not is_valid_code(code):
        return False, "Lỗi: Mã vận đơn sai chữ số kiểm tra"
    if recipient == "":
        return False, "Lỗi: Vui lòng nhập tên người nhận"
    if find_parcel(parcels, code) is not None:
        return False, "Lỗi: Mã vận đơn đã được nhận"
    parcels.append({"code": code, "recipient": recipient})
    return True, "Đã nhận đơn " + code + "."


def find_parcel(parcels, code, index=0):
    """Tìm đơn theo mã, không dùng vòng lặp."""
    if index >= len(parcels):
        return None
    parcel = parcels[index]
    parcel_code = parcel.get("code", parcel.get("ma", ""))
    if clean(str(parcel_code)) == clean(code):
        return parcel
    return find_parcel(parcels, code, index + 1)


def invalid_codes(codes):
    """Trả về danh sách mã sai, giữ nguyên thứ tự."""
    if codes == []:
        return []
    first = clean(codes[0])
    rest = invalid_codes(codes[1:])
    if not is_valid_format(first) or not is_valid_code(first):
        return [first] + rest
    return rest


def make_parcels():
    """Ba đơn mẫu đã nhận."""
    return [
        {"code": "JT8402193752", "recipient": "Nguyễn An"},
        {"code": "JT2604559019", "recipient": "Trần Bình"},
        {"code": "JT1234567897", "recipient": "Lê Minh"},
    ]
