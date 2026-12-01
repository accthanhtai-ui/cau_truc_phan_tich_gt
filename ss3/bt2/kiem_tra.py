"""Bộ tự kiểm tra 7 mục. Chạy: python kiem_tra.py"""

import inspect
import os
import subprocess
import sys
import threading
import time

import quet_the
from quet_the import (
    make_logs, make_big_logs, parse_time, validate_card,
    latest_logs, add_log, count_card, busiest_hour, benchmark
)


def phai_bao_loi(thong_bao, ham):
    try:
        ham()
    except ValueError as loi:
        assert str(loi) == thong_bao, f"Nhận được: {loi}"
        return
    raise AssertionError("Không phát sinh ValueError như yêu cầu")


def test_du_lieu_mau_va_xem_moi_nhat():
    logs = make_logs()
    assert len(logs) == 8
    assert logs[0][1] == 470 and logs[-1][1] == 810
    assert latest_logs(logs, "3") == [
        ["VT4096", 810], ["VT3001", 725], ["VT1024", 720]
    ]
    assert len(latest_logs(logs, "99")) == 8
    assert logs[0][0] == "VT1024"


def test_gio_va_ma_the():
    assert parse_time("07:05") == 425
    for gio in ["7:05", "24:00", "08:60", "08-30"]:
        phai_bao_loi(
            "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59",
            lambda gio=gio: parse_time(gio)
        )
    assert validate_card("vt1024") == "VT1024"
    for ma in ["VT123", "VT12345", "AB1234", "VT12A4"]:
        phai_bao_loi(
            "Mã thẻ phải gồm VT và 4 chữ số",
            lambda ma=ma: validate_card(ma)
        )


def test_ghi_luot_va_gio_lui():
    logs = make_logs()
    assert add_log(logs, "vt7777", "13:30") == ["VT7777", 810]
    assert logs[-1] == ["VT7777", 810]
    phai_bao_loi(
        "Giờ quẹt không được sớm hơn lượt trước (13:30)",
        lambda: add_log(logs, "VT8888", "13:29")
    )
    phai_bao_loi(
        "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59",
        lambda: add_log(logs, "VT8888", "24:00")
    )
    assert logs[-1] == ["VT7777", 810]


def test_tra_cuu():
    logs = make_logs()
    assert count_card(logs, "vt1024") == 3
    assert busiest_hour(logs) == (8, 3)
    # Đồng hạng phải chọn giờ sớm hơn.
    tie_logs = [["VT0001", 60], ["VT0002", 120]]
    assert busiest_hour(tie_logs) == (1, 1)


def test_du_lieu_lon():
    logs = make_big_logs(200000)
    ket_qua = []
    loi = []

    def chay():
        try:
            ket_qua.append((count_card(logs, "VT0001"), busiest_hour(logs)))
        except BaseException as error:
            loi.append(error)

    bat_dau = time.perf_counter()
    thread = threading.Thread(target=chay, daemon=True)
    thread.start()
    thread.join(3)
    assert not thread.is_alive(), "Tra cứu 200.000 lượt vượt quá 3 giây"
    assert not loi, loi
    assert ket_qua and time.perf_counter() - bat_dau < 3


def test_benchmark_va_do_phuc_tap():
    ket_qua = benchmark()
    assert [dong[0] for dong in ket_qua] == [20000, 40000, 80000]
    assert all(dong[1] > 0 and dong[3] > 0 for dong in ket_qua)
    source = inspect.getsource(quet_the.busiest_hour)
    assert "24" in source and "dem_theo_gio" in source


def test_menu_cli():
    lua_chon = [
        "1", "3", "3", "2", "3", "1", "vt1024",
        "2", "vt8888", "13:29",
        "2", "bad", "14:00",
        "2", "VT1234", "14:00",
        "2", "VT1234", "14:05",
        "1", "0", "1", "99",
        "3", "8",
        "3", "1", "bad",
        "4", "9", "5"
    ]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    ket_qua = subprocess.run(
        [sys.executable, "-S", "main.py"],
        input="\n".join(lua_chon) + "\n",
        capture_output=True, text=True, encoding="utf-8", timeout=15, env=env
    )
    assert "Traceback" not in ket_qua.stderr, ket_qua.stderr
    output = ket_qua.stdout
    thong_bao_can_co = [
        "1. 13:30 | VT4096",
        "Giờ đông nhất: 08:00-08:59 với 3 lượt.",
        "Thẻ VT1024 quẹt 3 lượt.",
        "Lỗi: Giờ quẹt không được sớm hơn lượt trước (13:30)",
        "Lỗi: Mã thẻ phải gồm VT và 4 chữ số",
        "Đã ghi: 14:05 | VT1234",
        "Lỗi: Số lượt phải là số nguyên dương",
        "Lựa chọn không hợp lệ.",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Đã lưu nhật ký. Tạm biệt!"
    ]
    for thong_bao in thong_bao_can_co:
        assert thong_bao in output, f"Thiếu thông báo: {thong_bao}"


KIEM_TRA = [
    ("Dữ liệu mẫu và xem lượt mới nhất", test_du_lieu_mau_va_xem_moi_nhat),
    ("Kiểm tra định dạng giờ và mã thẻ", test_gio_va_ma_the),
    ("Ghi lượt mới và phát hiện giờ lùi", test_ghi_luot_va_gio_lui),
    ("Tra cứu số lượt và giờ đông nhất", test_tra_cuu),
    ("Xử lý 200.000 lượt trong 3 giây", test_du_lieu_lon),
    ("Benchmark và bộ nhớ phụ giờ đông nhất", test_benchmark_va_do_phuc_tap),
    ("Chạy thử main.py với dữ liệu sai/menu sai", test_menu_cli),
]


if __name__ == "__main__":
    so_muc_dat = 0
    for ten, ham_kiem_tra in KIEM_TRA:
        try:
            ham_kiem_tra()
            print("ĐẠT      |", ten)
            so_muc_dat += 1
        except Exception as loi:
            print("CHƯA ĐẠT |", ten, "-", loi)
    print(f"Kết quả: {so_muc_dat}/{len(KIEM_TRA)} mục đạt")
