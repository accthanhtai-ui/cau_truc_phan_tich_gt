"""Bộ kiểm tra tự chạy cho bài Pharmacity."""
import subprocess
import sys
from don_thuoc import (
    make_orders, compact, drop_cancelled, merge_duplicates,
    reverse_in_place, add_order, cancel_order
)


def chay():
    # 1. Kiểm tra dữ liệu mẫu
    ds = make_orders()
    assert len(ds) == 9

    # 2. Compact giữ thứ tự MOI và đếm phép gán
    ds = make_orders()
    so_bo, so_gan = compact(ds)
    assert so_bo == 2 and so_gan == 7
    assert all(don[1] == "MOI" for don in ds)
    assert [don[0] for don in ds] == [
        "PC1001", "PC1003", "PC1003", "PC1003",
        "PC1004", "PC1005", "PC1005"
    ]

    # 3. Bỏ HUY trên danh sách thường và danh sách rỗng
    ds = [["PC0001", "HUY", 1], ["PC0002", "MOI", 2]]
    assert drop_cancelled(ds) == 1 and ds[0][0] == "PC0002"
    assert drop_cancelled([]) == 0

    # 4. Chỉ gộp bản trùng liền nhau
    ds = [["A", "MOI", 1], ["B", "MOI", 2], ["A", "MOI", 1]]
    assert merge_duplicates(ds) == 0 and len(ds) == 3
    ds = [["A", "MOI", 1], ["A", "MOI", 1], ["B", "MOI", 2]]
    assert merge_duplicates(ds) == 1 and len(ds) == 2

    # 5. Đảo danh sách rỗng, một phần tử và nhiều phần tử
    ds = []
    reverse_in_place(ds)
    ds = [1]
    reverse_in_place(ds)
    assert ds == [1]
    ds = [1, 2, 3]
    reverse_in_place(ds)
    assert ds == [3, 2, 1]

    # 6. Kiểm tra nhận đơn, hủy đơn và dữ liệu sai
    ds = []
    assert add_order(ds, "pc1234", 1000)[0] is True
    assert add_order(ds, "SAI", 1000)[0] is False
    assert add_order(ds, "PC1235", 0)[0] is False
    assert cancel_order(ds, "PC1234")[0] == 1
    assert cancel_order(ds, "PC1234")[0] == 0

    # 7. Kiểm tra CLI có dữ liệu sai, menu sai và các thông báo
    nhap = "4\n2\n3\npc1005\n4\n1\n2\nabc\nx\n0\n4\n9\n5\n"
    ket_qua = subprocess.run(
        [sys.executable, "main.py"], input=nhap, text=True,
        capture_output=True, timeout=5
    )
    assert ket_qua.returncode == 0
    assert "Đã gộp 3 đơn trùng. Còn 6 đơn." in ket_qua.stdout
    assert "Đã hủy 1 đơn." in ket_qua.stdout
    assert "Đã bỏ 3 đơn hủy. Còn 3 đơn." in ket_qua.stdout
    assert "Lỗi:" in ket_qua.stdout
    print("Đạt cả 7 mục kiểm tra Pharmacity.")


if __name__ == "__main__":
    chay()
