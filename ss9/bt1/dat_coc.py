"""Module danh sách liên kết đơn cho CellphoneS Pre-order CLI."""

import re


class Node:
    """Một node trong danh sách liên kết đơn."""

    def __init__(self, value):
        self.value = value
        self.next = None


def make_list():
    """Tạo danh sách mẫu KH101 đến KH105."""
    head = Node("KH101")
    current = head
    for ma_khach in ("KH102", "KH103", "KH104", "KH105"):
        current.next = Node(ma_khach)
        current = current.next
    return head


def to_text(head):
    """Đổi danh sách từ head thành chuỗi để hiển thị."""
    parts = []
    current = head
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    return " -> ".join(parts) + (" -> " if parts else "") + "None"


class PreorderList:
    """Danh sách đặt cọc, quản lý cả head và tail."""

    def __init__(self, head=None):
        self.head = head
        self.tail = None
        current = head
        while current is not None:
            self.tail = current
            current = current.next

    def count(self):
        """Đếm số khách hiện có."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def contains(self, ma_khach):
        """Kiểm tra mã khách đã có trong danh sách chưa."""
        current = self.head
        while current is not None:
            if current.value == ma_khach:
                return True
            current = current.next
        return False

    def get(self, position):
        """Lấy node tại vị trí đếm từ 1."""
        if not isinstance(position, int) or position < 1:
            raise IndexError("Vị trí không hợp lệ")
        current = self.head
        index = 1
        while current is not None and index < position:
            current = current.next
            index += 1
        if current is None:
            raise IndexError("Vị trí không hợp lệ")
        return current

    def insert_at(self, position, ma_khach):
        """Chèn một khách vào vị trí từ 1 đến n + 1."""
        total = self.count()
        if not isinstance(position, int) or position < 1 or position > total + 1:
            raise IndexError("Vị trí không hợp lệ")

        new_node = Node(ma_khach)

        if position == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        previous = self.get(position - 1)
        new_node.next = previous.next
        previous.next = new_node
        if new_node.next is None:
            self.tail = new_node

    def append(self, ma_khach):
        """Thêm khách mới vào cuối danh sách."""
        self.insert_at(self.count() + 1, ma_khach)

    def remove_at(self, position):
        """Hủy khách tại vị trí từ 1 đến n và trả về mã khách."""
        total = self.count()
        if not isinstance(position, int) or position < 1 or position > total:
            raise IndexError("Vị trí không hợp lệ")

        if position == 1:
            removed = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            removed.next = None
            return removed.value

        previous = self.get(position - 1)
        removed = previous.next
        previous.next = removed.next
        if removed is self.tail:
            self.tail = previous
        removed.next = None
        return removed.value

    def page(self, start, page_size=3):
        """Trả về tối đa page_size cặp (vị trí, mã khách), bắt đầu từ start."""
        if not isinstance(start, int) or start < 1:
            raise IndexError("Vị trí không hợp lệ")
        result = []
        current = self.head
        index = 1
        while current is not None and index < start:
            current = current.next
            index += 1
        while current is not None and len(result) < page_size:
            result.append((index, current.value))
            current = current.next
            index += 1
        if not result:
            raise IndexError("Vị trí không hợp lệ")
        return result


def is_valid_code(ma_khach):
    """Mã khách gồm KH và đúng ba chữ số."""
    return isinstance(ma_khach, str) and re.fullmatch(r"KH\d{3}", ma_khach) is not None
