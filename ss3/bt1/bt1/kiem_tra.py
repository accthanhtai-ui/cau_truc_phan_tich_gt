"""Tự kiểm tra bài làm. Chạy bằng: python kiem_tra.py"""
import inspect
import os
import subprocess
import sys
import threading

import doanh_so
from doanh_so import (
    make_staff, find_staff, add_sales, remove_staff, ranking,
    best_and_worst, count_kpi, average_sales
)


def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message, f'Báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'Phải báo lỗi "{message}"')


def codes(rows):
    return [row[0] for row in rows]


def check_find_update():
    staff = make_staff()
    assert find_staff(staff, " nv04 ")[1] == "Phạm Quỳnh"
    assert find_staff(staff, "NV09") is None
    assert add_sales(staff, "nv05", "25")[2] == 85
    raises("Không có nhân viên NV09", lambda: add_sales(staff, "nv09", "10"))
    for bad in ["0", "-5", "2.5", "x"]:
        raises("Doanh số phải là số nguyên dương", lambda: add_sales(staff, "NV01", bad))
    assert staff[0][2] == 120


def check_remove():
    staff = make_staff()
    assert remove_staff(staff, "nv03")[0] == "NV03"
    assert codes(staff) == ["NV01", "NV02", "NV04", "NV05"]
    raises("Không có nhân viên NV03", lambda: remove_staff(staff, "NV03"))


def check_ranking():
    staff = make_staff()
    assert codes(ranking(staff)) == ["NV03", "NV01", "NV02", "NV04", "NV05"]
    assert codes(staff) == ["NV01", "NV02", "NV03", "NV04", "NV05"]


def check_best_worst():
    best, worst = best_and_worst(make_staff())
    assert (best[0], worst[0]) == ("NV03", "NV05")
    tie = [["A", "x", 5], ["B", "y", 9], ["C", "z", 9], ["D", "t", 5]]
    best, worst = best_and_worst(tie)
    assert (best[0], worst[0]) == ("B", "A")
    assert best_and_worst([]) == (None, None)


def check_one_pass():
    source = inspect.getsource(doanh_so.best_and_worst)
    assert "sort" not in source and "max(" not in source and "min(" not in source
    big = [["X", "y", (k * 7919) % 100003] for k in range(200000)]
    result = []
    errors = []

    def task():
        try:
            result.append(best_and_worst(big))
        except BaseException as error:
            errors.append(error)

    worker = threading.Thread(target=task, daemon=True)
    worker.start()
    worker.join(2)
    assert result and not errors, "200.000 nhân viên quá 2 giây"
    best, worst = result[0]
    assert best[2] == 100002 and worst[2] == 0


def check_stats():
    staff = make_staff()
    assert count_kpi(staff, "100") == 2
    assert count_kpi(staff, "95") == 4
    raises("Ngưỡng KPI phải là số nguyên dương", lambda: count_kpi(staff, "ba"))
    assert average_sales(staff) == 104.0 and average_sales([]) is None


def check_cli():
    keys = [
        "1", "2", "3", "4", "1", "100",
        "2", "1", "nv05", "25", "1", "1",
        "4", "2", "2", "2", "NV09", "2", "1", "NV01", "-5",
        "2", "2", "nv03", "3", "4", "1", "ba", "4", "7", "2",
        "2", "NV01", "2", "2", "NV02", "2", "2", "NV04", "2",
        "2", "NV05", "3", "1", "4", "6", "5"
    ]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    run = subprocess.run(
        [sys.executable, "main.py"], input="\n".join(keys) + "\n",
        capture_output=True, text=True, encoding="utf-8", timeout=10, env=env
    )
    assert "Traceback" not in run.stderr, run.stderr
    output = run.stdout
    required = [
        "1. NV03 | Lê Phong | 150 triệu",
        "3. NV02 | Trần Mai | 95 triệu",
        "4. NV04 | Phạm Quỳnh | 95 triệu",
        "Đạt KPI 100 triệu: 2/5 nhân viên.",
        "Đã cập nhật: NV05 | Đỗ Khoa | 85 triệu",
        "5. NV05 | Đỗ Khoa | 85 triệu",
        "Doanh số trung bình: 109,0 triệu.",
        "Lỗi: Không có nhân viên NV09",
        "Lỗi: Doanh số phải là số nguyên dương",
        "Đã xóa NV03 - Lê Phong. Còn 4 nhân viên.",
        "Cao nhất: NV01 | Nguyễn Hải | 120 triệu",
        "Thấp nhất: NV05 | Đỗ Khoa | 85 triệu",
        "Lỗi: Ngưỡng KPI phải là số nguyên dương",
        "Lựa chọn không hợp lệ.",
        "Đã xóa NV05 - Đỗ Khoa. Còn 0 nhân viên.",
        "Chưa có nhân viên nào.",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Đã chốt bảng doanh số. Tạm biệt!"
    ]
    vi_tri = 0
    for dong in required:
        vi_tri_moi = output.find(dong, vi_tri)
        assert vi_tri_moi >= 0, f'Không thấy "{dong}" hoặc sai thứ tự'
        vi_tri = vi_tri_moi + len(dong)


CHECKS = [
    ("tìm và cộng doanh số, dữ liệu sai", check_find_update),
    ("xóa nhân viên nghỉ việc", check_remove),
    ("xếp hạng không đổi thứ tự bảng", check_ranking),
    ("cao nhất và thấp nhất, bằng nhau, bảng rỗng", check_best_worst),
    ("cao nhất và thấp nhất trong một lượt với 200.000 nhân viên", check_one_pass),
    ("đếm đạt KPI và doanh số trung bình", check_stats),
    ("chạy thử main.py với các thao tác mẫu", check_cli),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except Exception as error:
            print("CHƯA ĐẠT |", name, "-", error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
