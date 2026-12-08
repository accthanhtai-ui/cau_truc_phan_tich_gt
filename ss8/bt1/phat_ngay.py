class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, code):
        node = Node(code)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node
        self.size += 1

    def add_last(self, code):
        node = Node(code)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, code):
        current = self.head
        while current is not None:
            if current.value == code:
                return current
            current = current.next
        return None

    def to_text(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return " -> ".join(result) + " -> None"


def play_now(playlist, code):
    if playlist.head is None:
        return False

    if playlist.head.value == code:
        return True

    prev = playlist.head
    current = playlist.head.next

    while current is not None:
        if current.value == code:
            prev.next = current.next

            if current is playlist.tail:
                playlist.tail = prev

            playlist.size -= 1
            playlist.add_first(code)
            return True

        prev = current
        current = current.next

    return False


playlist = Playlist()
for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
    playlist.add_last(code)

print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
print("Danh sách phát:", playlist.to_text(), "| bài cuối:", playlist.tail.value)
print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
playlist.add_last("ZM005")
print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

empty = Playlist()
print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))
