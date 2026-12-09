"""Module lịch sử xem dùng danh sách liên kết đôi."""

class DNode:
    """Một node có liên kết đến node trước và node sau."""

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


def make_history():
    """Tạo lịch sử mẫu theo thứ tự cũ nhất đến mới nhất."""
    ten_phim = [
        "Hành trình biển xanh",
        "Bếp nhà mình tập 3",
        "Trận cầu đỉnh cao",
        "Hoạt hình Thỏ con",
    ]
    head = None
    tail = None
    for ten in ten_phim:
        node = DNode(ten)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            node.prev = tail
            tail = node
    return head


def to_text(head):
    """In nội dung từ cũ nhất đến mới nhất."""
    parts = []
    current = head
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    return " -> ".join(parts) + (" -> " if parts else "") + "None"


class WatchHistory:
    """Lịch sử xem tối đa 6 mục, head là mục cũ nhất."""

    LIMIT = 6

    def __init__(self, head=None):
        self.head = head
        self.tail = None
        self.size = 0
        current = head
        previous = None
        while current is not None:
            current.prev = previous
            previous = current
            self.tail = current
            self.size += 1
            current = current.next
        if self.tail is not None:
            self.tail.next = None

    def to_text_backward(self):
        """In từ mới nhất về cũ nhất."""
        parts = []
        current = self.tail
        while current is not None:
            parts.append(str(current.value))
            current = current.prev
        return " -> ".join(parts) + (" -> " if parts else "") + "None"

    def add_first(self, ten_phim):
        """Thêm mục vào đầu, không duyệt danh sách."""
        node = DNode(ten_phim)
        node.next = self.head
        if self.head is None:
            self.head = self.tail = node
        else:
            self.head.prev = node
            self.head = node
        self.size += 1

    def add_last(self, ten_phim):
        """Thêm mục vào cuối, không duyệt danh sách."""
        node = DNode(ten_phim)
        node.prev = self.tail
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def remove_first(self):
        """Xóa mục cũ nhất, không duyệt danh sách."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để xóa")
        removed = self.head
        self.head = removed.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None
        removed.next = None
        removed.prev = None
        self.size -= 1
        return removed.value

    def remove_last(self):
        """Xóa mục mới nhất, không duyệt danh sách."""
        if self.tail is None:
            raise IndexError("danh sách rỗng, không có phần tử để xóa")
        removed = self.tail
        self.tail = removed.prev
        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
        removed.prev = None
        removed.next = None
        self.size -= 1
        return removed.value

    def add_watched(self, ten_phim):
        """Ghi phim vừa xem ở cuối; quá giới hạn thì bỏ mục cũ nhất."""
        self.add_last(ten_phim)
        if self.size > self.LIMIT:
            self.remove_first()

    def import_old(self, ten_phim):
        """Nhập một mục cũ vào đầu nếu lịch sử còn chỗ."""
        if self.size >= self.LIMIT:
            return False
        self.add_first(ten_phim)
        return True


def is_valid_title(ten_phim):
    """Tên phim phải có nội dung và không quá 40 ký tự."""
    return isinstance(ten_phim, str) and 0 < len(ten_phim.strip()) <= 40
