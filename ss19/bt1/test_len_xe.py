from len_xe import boarding_order


def test_kich_ban_chinh():
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]
    assert boarding_order(app, counter) == ["V512", "V108", "V430", "V220", "V601", "V305"]


def test_app_rong():
    counter = [("07:00", "C1"), ("08:00", "C2")]
    assert boarding_order([], counter) == ["C1", "C2"]


def test_counter_rong():
    app = [("07:00", "A1"), ("08:00", "A2")]
    assert boarding_order(app, []) == ["A1", "A2"]


def test_quay_con_nhieu_ve():
    app = [("07:00", "A1")]
    counter = [("07:01", "C1"), ("07:02", "C2"), ("07:03", "C3")]
    assert boarding_order(app, counter) == ["A1", "C1", "C2", "C3"]


def test_app_con_nhieu_ve():
    app = [("07:01", "A1"), ("07:02", "A2"), ("07:03", "A3")]
    counter = [("07:00", "C1")]
    assert boarding_order(app, counter) == ["C1", "A1", "A2", "A3"]


def test_cung_gio_app_uu_tien_va_khong_sua_dau_vao():
    app = [("07:05", "A1")]
    counter = [("07:05", "C1")]
    app_copy = app[:]
    counter_copy = counter[:]
    assert boarding_order(app, counter) == ["A1", "C1"]
    assert app == app_copy
    assert counter == counter_copy
