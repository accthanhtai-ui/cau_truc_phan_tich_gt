"""Bộ tự kiểm tra 4 nhóm: hàm, edge cases, hiệu năng và giao diện CLI."""
import subprocess
import sys
import time
from nhap_lo import make_stock, normalize, first_duplicate, import_batch, find_code


def kiem_tra_ham():
    stock = make_stock()
    assert len(stock) == 5
    assert normalize(" ah000201 ") == "AH000201"
    assert first_duplicate(["AH000201", "AH000202", "AH000203", "AH000202", "AH000201"]) == (4, 2, "AH000202")
    assert first_duplicate(["AH000201", "ah000201"]) == (2, 1, "AH000201")
    assert first_duplicate(["AH000201", "AH000202"]) is None
    positions = {code: i for i, code in enumerate(stock, start=1)}
    assert find_code("ah000105", positions) == 3
    assert find_code("AH999999", positions) is None


def kiem_tra_nhap_lo():
    stock = make_stock()
    known = set(stock)
    positions = {code: i for i, code in enumerate(stock, start=1)}
    them, bo = import_batch(stock, ["ah000201", "AH000201", "AH000102", "AH000202"], known, positions)
    assert them == 2
    assert bo == ["AH000201", "AH000102"]
    assert stock[-2:] == ["AH000201", "AH000202"]
    assert positions["AH000202"] == 7
    ban_dau = stock.copy()
    try:
        import_batch(stock, ["AH000301", "SAI"], known, positions)
    except ValueError:
        pass
    else:
        raise AssertionError("Lô sai phải phát sinh ValueError")
    assert stock == ban_dau
    try:
        import_batch(stock, [], known, positions)
    except ValueError as loi:
        assert str(loi) == "Lô không có mã nào"
    else:
        raise AssertionError("Lô rỗng phải phát sinh ValueError")


def kiem_tra_hieu_nang():
    codes = [f"AH{i:06d}" for i in range(200_000)]
    bat_dau = time.perf_counter()
    assert first_duplicate(codes) is None
    thoi_gian = time.perf_counter() - bat_dau
    assert thoi_gian < 2.0, f"Kiểm tra lô chạy {thoi_gian:.3f}s, vượt 2 giây"


def kiem_tra_cli():
    du_lieu = "\n".join([
        "1", "2", "AH000201, AH000202, ah000201", "2", "AH000301,AH000302",
        "2", "", "3", "AH000301,AH000301,AH000102", "3", "AH000401,SAI",
        "4", "ah000301", "4", "AH999999", "4", "BAD", "9", "5", ""
    ])
    ket_qua = subprocess.run([sys.executable, "main.py"], input=du_lieu, text=True,
                             capture_output=True, timeout=10)
    assert ket_qua.returncode == 0, ket_qua.stderr
    for chuoi in [
        "Có 5 mã", "Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)",
        "Lô 2 mã: không có mã lặp", "Lỗi: Lô không có mã nào",
        "Đã nhập 1 mã, bỏ 2 mã trùng", "Mã bị bỏ: AH000301, AH000102",
        "Lỗi: Mã đơn không hợp lệ: SAI", "Mã AH000301 ở vị trí 6",
        "Chưa có mã AH999999", "Lỗi: Mã đơn không hợp lệ: BAD",
        "Hệ thống có 6 mã. Tạm biệt!"
    ]:
        assert chuoi in ket_qua.stdout, chuoi


def main():
    kiem_tra_ham()
    kiem_tra_nhap_lo()
    kiem_tra_hieu_nang()
    kiem_tra_cli()
    print("Đạt cả 4 mục kiểm tra.")


if __name__ == "__main__":
    main()
