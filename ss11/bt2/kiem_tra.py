"""Kiểm tra tự động nghiệp vụ và luồng menu."""
import subprocess
import sys
from collections import deque
from man_hinh_bep import (
    make_board, add_order, finish_order, keep_last_del,
    keep_last_slice, keep_last_deque
)


def run_tests():
    # Mục 1: màn hình ban đầu có năm đơn và giới hạn sáu.
    board = make_board()
    assert len(board.orders) == 5
    assert board.orders.maxlen == 6

    # Mục 2: thêm đơn khi chưa đầy và khi đã đầy.
    code, removed, error = add_order(board, "Cơm gà")
    assert code == "JB006" and removed is None and error is None
    code, removed, error = add_order(board, "Khoai tây chiên")
    assert code == "JB007" and removed[0] == "JB001"

    # Mục 3: hoàn thành đơn và kiểm tra mã không phân biệt hoa thường.
    assert finish_order(board, "jb003")
    assert not finish_order(board, "JB999")
    assert len(board.orders) == 5

    # Mục 4: ba cách giữ N phần tử giống nhau, kể cả ít hơn N.
    values = list(range(20))
    assert keep_last_del(values, 6) == values[-6:]
    assert keep_last_slice(values, 6) == values[-6:]
    assert keep_last_deque(values, 6) == values[-6:]
    assert keep_last_deque([1, 2], 5) == [1, 2]
    assert isinstance(deque(maxlen=6), deque)

    # Mục 5: chạy CLI có dữ liệu sai, thao tác đầy màn hình và thoát.
    input_data = "\n".join([
        "1", "2", "Cơm gà sốt cay", "2", "Khoai tây chiên",
        "1", "3", "jb002", "3", "JB999", "2", "   ",
        "9", "5"
    ]) + "\n"
    result = subprocess.run(
        [sys.executable, "main.py"], input=input_data, text=True,
        capture_output=True, timeout=5
    )
    output = result.stdout
    assert result.returncode == 0
    assert "Đang hiện 5/6 đơn" in output
    assert "Đã thêm JB006: Cơm gà sốt cay." in output
    assert "Đã thêm JB007: Khoai tây chiên." in output
    assert "JB001 rời màn hình." in output
    assert "Không tìm thấy mã đơn trên màn hình." in output
    assert "Tên món không được để trống" in output
    assert "Lựa chọn không hợp lệ" in output
    print("Đạt 5/5 mục kiểm tra.")


if __name__ == "__main__":
    run_tests()
