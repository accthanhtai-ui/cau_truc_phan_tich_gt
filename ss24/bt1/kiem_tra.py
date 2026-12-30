"""Bộ tự kiểm tra 4 nhóm: hàm, biên, hiệu năng và giao diện CLI."""
import subprocess
import sys
import time
from chuyen_theo_gio import make_trips, check_window, window_sums, busiest, quietest, moving_average


def kiem_tra_ham():
    trips = make_trips()
    assert len(trips) == 24
    assert check_window(1, 24) and check_window(24, 24)
    assert not check_window(0, 24) and not check_window(25, 24)
    assert window_sums(trips, 3)[:5] == [80, 50, 45, 90, 260]
    assert busiest(trips, 3) == (17, 1410)
    assert busiest(trips, 1) == (8, 510)
    assert quietest(trips, 24) == (0, sum(trips))
    assert len(moving_average(trips, 3)) == 22
    assert window_sums(trips, 25) == []
    assert busiest(trips, 0) is None
    assert trips == make_trips()


def kiem_tra_cua_so_truot():
    data = [1, 2, 3, 4, 5]
    assert window_sums(data, 3) == [6, 9, 12]
    assert window_sums(data, 1) == data
    assert window_sums(data, 5) == [15]


def kiem_tra_hieu_nang():
    data = [1] * 300_000
    bat_dau = time.perf_counter()
    ket_qua = window_sums(data, 100_000)
    thoi_gian = time.perf_counter() - bat_dau
    assert len(ket_qua) == 200_001
    assert all(x == 100_000 for x in ket_qua[:3])
    assert thoi_gian < 2.0, f"Cửa sổ trượt chạy {thoi_gian:.3f}s, vượt 2 giây"


def kiem_tra_cli():
    lenh = [sys.executable, "main.py"]
    du_lieu = "\n".join(["2", "3", "2", "1", "2", "4", "0", "2", "25", "x", "4", "24", "5", ""])
    ket_qua = subprocess.run(lenh, input=du_lieu, text=True, capture_output=True, timeout=10)
    assert ket_qua.returncode == 0, ket_qua.stderr
    for chuoi in ["Đông nhất: 17h-19h, 1410 chuyến", "Đông nhất: 8h-8h, 510 chuyến",
                  "Lỗi: Số giờ phải là số nguyên từ 1 đến 24", "Trung bình trượt 24 giờ (1 khung):",
                  "Tạm biệt!"]:
        assert chuoi in ket_qua.stdout, chuoi


def main():
    kiem_tra_ham()
    kiem_tra_cua_so_truot()
    kiem_tra_hieu_nang()
    kiem_tra_cli()
    print("Đạt cả 4 mục kiểm tra.")


if __name__ == "__main__":
    main()
