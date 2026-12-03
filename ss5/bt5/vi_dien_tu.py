"""Các hàm nghiệp vụ cho lịch sử ví ZaloPay."""
import timeit

RECURSION_SAFE = 500


def make_txs():
    """Sáu giao dịch mẫu, số dư 411.000đ; ZP003 là khoản chi lớn nhất."""
    return [
        ["ZP001", "NAP", 500000],
        ["ZP002", "NAP", 100000],
        ["ZP003", "CHI", 120000],
        ["ZP004", "CHI", 80000],
        ["ZP005", "NAP", 50000],
        ["ZP006", "CHI", 39000],
    ]


def make_big_txs(n):
    """Tạo n giao dịch giả lập để kiểm tra lịch sử dài."""
    return [[f"GT{i + 1:06d}", "NAP" if i % 2 == 0 else "CHI", 1000]
            for i in range(n)]


def net_rec(txs, index=0):
    """Tính số dư bằng đệ quy theo chỉ số, không cắt list."""
    if index >= len(txs):
        return 0
    tx = txs[index]
    amount = tx[2]
    if tx[1] == "CHI":
        amount = -amount
    return amount + net_rec(txs, index + 1)


def net_loop(txs):
    """Tính số dư bằng vòng lặp."""
    total = 0
    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        elif tx[1] == "CHI":
            total -= tx[2]
    return total


def largest_spend(txs, index=0, best=None):
    """Tìm khoản CHI lớn nhất; nếu bằng nhau giữ khoản xuất hiện trước."""
    if index >= len(txs):
        return best
    tx = txs[index]
    if tx[1] == "CHI" and (best is None or tx[2] > best[2]):
        best = tx
    return largest_spend(txs, index + 1, best)


def balance(txs):
    """Trả về (số dư, tên phương pháp, số giao dịch, khoản chi lớn nhất)."""
    count = len(txs)
    if count <= RECURSION_SAFE:
        amount = net_rec(txs)
        method = "đệ quy"
        largest = largest_spend(txs)
    else:
        amount = net_loop(txs)
        method = "vòng lặp"
        largest = None
    return amount, method, count, largest


def add_tx(txs, tx_type, amount):
    """Thêm giao dịch hợp lệ.

    Lỗi: Loại giao dịch phải là NAP hoặc CHI
    Lỗi: Số tiền phải là số nguyên dương
    Lỗi: Số dư không đủ: còn <số dư>đ
    """
    tx_type = str(tx_type).strip().upper()
    if tx_type not in ("NAP", "CHI"):
        return False, "Lỗi: Loại giao dịch phải là NAP hoặc CHI"
    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        return False, "Lỗi: Số tiền phải là số nguyên dương"
    current = net_loop(txs)
    if tx_type == "CHI" and amount > current:
        return False, f"Lỗi: Số dư không đủ: còn {current:,}đ".replace(",", ".")
    next_number = len(txs) + 1
    tx_id = f"ZP{next_number:03d}"
    txs.append([tx_id, tx_type, amount])
    new_balance = current + amount if tx_type == "NAP" else current - amount
    return True, f"Đã ghi {tx_id}. Số dư: {new_balance:,}đ".replace(",", ".")


def recursion_fails(n):
    """Trả True nếu net_rec với n giao dịch gây RecursionError."""
    txs = make_big_txs(n)
    try:
        net_rec(txs)
        return False
    except RecursionError:
        return True


def benchmark():
    """Đo thời gian trung bình mỗi lần chạy (mili giây) cho n=200,400,800."""
    rows = []
    for n in (200, 400, 800):
        txs = make_big_txs(n)
        loops = 100
        rec_seconds = timeit.timeit(lambda: net_rec(txs), number=loops) / loops
        loop_seconds = timeit.timeit(lambda: net_loop(txs), number=loops) / loops
        rows.append((n, rec_seconds * 1000, loop_seconds * 1000))
    return rows
