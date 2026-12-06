"""Hàng chờ vòng có vùng lưu trữ cố định, không dịch phần tử."""


class KitchenQueue:
    def __init__(self, capacity):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._capacity = capacity
        self._data = [None] * capacity
        self._front = 0
        self._size = 0

    def enqueue(self, code):
        if self.is_full():
            return False
        # Công thức vòng: vị trí ghi = (đầu hàng + số phần tử) modulo capacity.
        rear = (self._front + self._size) % self._capacity
        self._data[rear] = code
        self._size += 1
        return True

    def dequeue(self):
        if self._size == 0:
            return None
        code = self._data[self._front]
        # Xóa tham chiếu cũ để không giữ đơn đã xử lý trong bộ nhớ.
        self._data[self._front] = None
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return code

    def peek(self):
        if self._size == 0:
            return None
        return self._data[self._front]

    def size(self):
        return self._size

    def is_full(self):
        return self._size == self._capacity

    def to_list(self):
        # Chỉ tạo list kết quả; không thay đổi hay dồn vùng _data.
        return [
            self._data[(self._front + offset) % self._capacity]
            for offset in range(self._size)
        ]


if __name__ == "__main__":
    queue = KitchenQueue(3)
    print("Thêm 4 đơn:", [queue.enqueue(code) for code in ("GF1", "GF2", "GF3", "GF4")])
    cooked = queue.dequeue()
    print(f"Nấu: {cooked} | đầu hàng: {queue.peek()} | hàng: {queue.to_list()}")
    print(f"Thêm GF5: {queue.enqueue('GF5')} | hàng: {queue.to_list()} | đầy: {queue.is_full()}")
    cooked_all = [queue.dequeue(), queue.dequeue(), queue.dequeue(), queue.dequeue()]
    print(f"Nấu hết: {cooked_all} | còn: {queue.size()}")

    large = KitchenQueue(50)
    cooked_count = 0
    for i in range(200000):
        large.enqueue(f"GF{i}")
        # Giữ lại 40 đơn mới nhất; mỗi đơn cũ hơn được nấu ngay.
        if large.size() > 40:
            large.dequeue()
            cooked_count += 1
    print(
        f"200.000 đơn, đã nấu: {cooked_count} | đang chờ: {large.size()} "
        f"| đầu hàng: {large.peek()}"
    )
