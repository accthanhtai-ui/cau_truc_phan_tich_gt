import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gom_tuyen import find_route


def test_kich_ban_de_bai():
    routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]
    assert [find_route(routes, x) for x in
            ["Q1-07", "BT-02", "Q1-01", "TD-11", "Q2-04", "AA-00"]] == [2, 0, 1, 5, None, None]


def test_list_rong_va_mot_phan_tu():
    assert find_route([], "A") is None
    assert find_route(["Q1-07"], "Q1-07") == 0
    assert find_route(["Q1-07"], "A") is None
    assert find_route(["Q1-07"], "Z") is None


def test_hai_phan_tu():
    routes = ["BT-02", "Q1-01"]
    assert find_route(routes, "BT-02") == 0
    assert find_route(routes, "Q1-01") == 1


def test_khong_co_va_bien_dau_cuoi():
    routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]
    assert find_route(routes, "BT-02") == 0
    assert find_route(routes, "TD-11") == 5
    assert find_route(routes, "Q2-04") is None
    assert find_route(routes, "AA-00") is None
