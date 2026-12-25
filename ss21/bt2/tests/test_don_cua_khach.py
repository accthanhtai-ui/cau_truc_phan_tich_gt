import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from don_cua_khach import insert_position, orders_of


def test_kich_ban_de_bai():
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
              ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]
    assert orders_of(orders, "KH03") == ["GH10047", "GH10052", "GH10088"]
    assert orders_of(orders, "KH01") == ["GH10021"]
    assert orders_of(orders, "KH04") == []
    assert orders_of(orders, "KH07") == ["GH10160", "GH10194"]


def test_insert_position_bien_va_list_rong():
    assert insert_position([], "KH03") == 0
    keys = ["KH01", "KH03", "KH03", "KH05", "KH07"]
    assert insert_position(keys, "AA00") == 0
    assert insert_position(keys, "ZZ99") == len(keys)


def test_nhieu_don_o_giua_va_cuoi():
    orders = [("KH01", "A"), ("KH03", "B"), ("KH03", "C"), ("KH03", "D"),
              ("KH05", "E"), ("KH07", "F"), ("KH07", "G")]
    assert orders_of(orders, "KH03") == ["B", "C", "D"]
    assert orders_of(orders, "KH07") == ["F", "G"]


def test_khach_khong_co_don_va_danh_sach_rong():
    assert orders_of([], "KH03") == []
    orders = [("KH03", "A"), ("KH05", "B")]
    assert orders_of(orders, "KH00") == []
    assert orders_of(orders, "KH99") == []
