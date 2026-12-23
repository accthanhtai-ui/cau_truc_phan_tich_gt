from chuyen_re_nhat import cheapest, merge_sort_by


def test_kich_ban_chinh():
    trips = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("07:00", 310, "FT102"),
             ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("13:00", 290, "FT105")]
    assert cheapest(trips, 3) == ["FT101", "FT103", "FT110"]
    assert cheapest(trips, 2) == ["FT101", "FT103"]
    assert trips[0][2] == "FT101"  # dữ liệu gốc vẫn còn nguyên


def test_k_khong_va_k_am():
    assert cheapest([("05:00", 100, "A")], 0) == []
    assert cheapest([("05:00", 100, "A")], -1) == []


def test_k_lon_hon_so_chuyen():
    trips = [("05:00", 100, "A"), ("06:00", 200, "B")]
    assert cheapest(trips, 10) == ["A", "B"]


def test_list_rong():
    assert cheapest([], 3) == []


def test_ba_chuyen_cung_gia_giu_thu_tu_gio():
    trips = [("05:00", 250, "A"), ("07:00", 250, "B"), ("09:00", 250, "C")]
    assert cheapest(trips, 3) == ["A", "B", "C"]
