"""Nghiệp vụ kiểm tra mẫu in Sapo bằng ngăn xếp liên kết."""

class Node:
    """Một nút của ngăn xếp liên kết."""
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedStack:
    """Ngăn xếp cài đặt bằng danh sách liên kết."""
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, value):
        self.top = Node(value, self.top)
        self.size += 1

    def pop(self):
        if self.is_empty():
            return None
        value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return value

    def peek(self):
        return None if self.is_empty() else self.top.data

    def is_empty(self):
        return self.top is None


def clean(value):
    """Chuẩn hóa khoảng trắng ở hai đầu chuỗi."""
    return value.strip() if isinstance(value, str) else ""


def make_templates():
    """Các mẫu in ban đầu."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}',
    ]


def check_template(template):
    """Kiểm tra mẫu.

    Trả về (True, "Hợp lệ") nếu đúng.
    Lỗi chi tiết:
    - Vị trí X: dấu ')' không có dấu mở tương ứng
    - Vị trí X: dấu ']' không có dấu mở tương ứng
    - Vị trí X: dấu '}' không có dấu mở tương ứng
    - Vị trí X: dấu ']' không khớp với '(' ở vị trí Y
    - Vị trí X: dấu ')' không khớp với '[' ở vị trí Y
    - Vị trí X: dấu '}' không khớp với '(' ở vị trí Y
    - Vị trí X: dấu nháy kép chưa được đóng
    - Vị trí X: dấu '{' chưa được đóng (tương tự với [ và ()
    """
    text = clean(template)
    if not text:
        return False, "Mẫu in không được để trống"

    opening = "([{"
    closing = ")]}"
    matching = {")": "(", "]": "[", "}": "{"}
    stack = LinkedStack()
    quote_position = None
    in_quote = False

    for index, char in enumerate(text, start=1):
        if char == '"':
            if not in_quote:
                in_quote = True
                quote_position = index
            else:
                in_quote = False
                quote_position = None
            continue

        if in_quote:
            continue

        if char in opening:
            stack.push((char, index))
        elif char in closing:
            if stack.is_empty():
                return False, f"Vị trí {index}: dấu '{char}' không có dấu mở tương ứng"
            open_char, open_position = stack.peek()
            if open_char != matching[char]:
                return False, (
                    f"Vị trí {index}: dấu '{char}' không khớp với "
                    f"'{open_char}' ở vị trí {open_position}"
                )
            stack.pop()

    if in_quote:
        return False, f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        open_char, open_position = stack.peek()
        return False, f"Vị trí {open_position}: dấu '{open_char}' chưa được đóng"

    return True, "Hợp lệ"


def add_template(templates, template):
    """Thêm mẫu hợp lệ; trả về (thành_công, thông_báo)."""
    text = clean(template)
    if not text:
        return False, "Mẫu in không được để trống"
    if len(text) > 200:
        return False, "Mẫu in không được dài hơn 200 ký tự"
    valid, message = check_template(text)
    if not valid:
        return False, message
    templates.append(text)
    return True, "Đã thêm mẫu in."


def get_templates(templates):
    """Trả về danh sách mẫu để giao diện hiển thị."""
    return list(templates)
