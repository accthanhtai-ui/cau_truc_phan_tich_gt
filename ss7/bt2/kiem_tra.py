"""Bộ kiểm tra tự chạy cho bài Ahamove."""
import subprocess
import sys
from lo_trinh import (
    make_route, insert_stop, remove_stop, reverse_range,
    reverse_route, rotate_route
)


def chay():
    # 1. Kiểm tra lộ trình mẫu
    route = make_route()
    assert len(route) == 5 and route[0] == "Kho Quận 1"

    # 2. Chèn đầu, giữa, cuối và dữ liệu sai
    route = ["A", "B", "C"]
    assert insert_stop(route, 1, "X")[1] == 3
    assert route == ["X", "A", "B", "C"]
    assert insert_stop(route, 3, "Y")[1] == 2
    assert insert_stop(route, len(route) + 1, "Z")[1] == 0
    truoc = route.copy()
    assert insert_stop(route, 99, "Sai")[0] is False
    assert insert_stop(route, 1, "   ")[0] is False
    assert route == truoc

    # 3. Xóa đầu, giữa, cuối và list rỗng
    route = ["A", "B", "C"]
    assert remove_stop(route, 1)[2] == 2
    assert remove_stop(route, 2)[2] == 0
    assert remove_stop(route, 1)[2] == 0
    assert route == []
    assert remove_stop(route, 1)[0] is False

    # 4. Đảo đoạn và đảo toàn bộ
    route = [1, 2, 3, 4]
    assert reverse_range(route, 1, 3) == 1
    assert route == [1, 4, 3, 2]
    assert reverse_route(route) == 2
    assert route == [2, 3, 4, 1]

    # 5. Xoay k=3, k=1, k=n và kiểm tra biên
    route = make_route()
    _, doi_cho, _ = rotate_route(route, 3)
    assert route == [
        "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền",
        "Kho Quận 1", "Chợ Bến Thành"
    ]
    assert doi_cho == 4
    route = ["A", "B", "C"]
    assert rotate_route(route, 1)[1] == 0 and route == ["A", "B", "C"]
    rotate_route(route, 3)
    assert route == ["C", "A", "B"]
    assert rotate_route(route, 4)[0] is False

    # 6. Kiểm tra CLI có nhập sai và thông báo đúng
    nhap = "1\n2\n2\nVincom Đồng Khởi\n2\n9\nX\n3\nabc\n4\n2\n3\n4\n1\n9\n5\n"
    ket_qua = subprocess.run(
        [sys.executable, "main.py"], input=nhap, text=True,
        capture_output=True, timeout=5
    )
    assert ket_qua.returncode == 0
    assert "1. Kho Quận 1 -> 2. Chợ Bến Thành" in ket_qua.stdout
    assert "Đã chèn vào vị trí 2 (dịch 4 điểm)." in ket_qua.stdout
    assert "Lỗi: Vị trí phải từ 1 đến 7" in ket_qua.stdout
    assert "Đã xoay lộ trình" in ket_qua.stdout
    assert "Lỗi:" in ket_qua.stdout
    print("Đạt cả 6 mục kiểm tra Ahamove.")


if __name__ == "__main__":
    chay()
