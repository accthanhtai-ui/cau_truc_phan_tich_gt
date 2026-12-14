"""Phần 1 (AI-0): bộ kiểm thử tự viết cho LinkedQueue, LinkedStack và LichSac (FR-01 – FR-03)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_bien_rong_va_lay_het_them_lai():
    """Kiểm tra hàng đợi rỗng, lỗi IndexError, lấy hết phần tử rồi thêm lại."""
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0

    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    # Thêm 1 phần tử rồi lấy hết, sau đó thêm lại
    q.enqueue("51K-111.11")
    assert q.size() == 1
    assert q.peek() == "51K-111.11"
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.head is None and q.tail is None

    q.enqueue("51K-222.22")
    q.enqueue("51K-333.33")
    assert q.to_list() == ["51K-222.22", "51K-333.33"]
    assert q.size() == 2


def test_queue_roi_hang_cac_vi_tri():
    """Kiểm tra roi_hang ở hàng rỗng, 1 phần tử, đầu, giữa, cuối và phần tử không tồn tại."""
    q = LinkedQueue()
    assert q.roi_hang("A") is False

    # Hàng chỉ có 1 phần tử
    q.enqueue("A")
    assert q.roi_hang("B") is False
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.head is None and q.tail is None and q.size() == 0

    # Hàng nhiều phần tử: xóa cuối, xóa đầu, xóa trùng lặp (chỉ xóa node đầu tiên)
    for x in ["X", "Y", "X", "Z"]:
        q.enqueue(x)
    assert q.roi_hang("Z") is True
    assert q.tail.value == "X"
    assert q.to_list() == ["X", "Y", "X"]

    assert q.roi_hang("X") is True
    assert q.head.value == "Y"
    assert q.to_list() == ["Y", "X"]
    assert q.size() == 2


def test_stack_bien_rong_mot_phan_tu_va_clear():
    """Kiểm tra ngăn xếp rỗng, lỗi IndexError, một phần tử và clear()."""
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    try:
        s.pop()
        assert False, "Phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    try:
        s.peek()
        assert False, "Phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    s.push(10)
    assert s.size() == 1
    assert s.pop() == 10
    assert s.is_empty() is True

    s.push(20)
    s.push(30)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


def test_lich_sac_trung_va_khong_ton_tai():
    """Kiểm tra đặt lịch trùng báo ValueError và hủy lịch không có trả False."""
    lich = LichSac()
    assert lich.huy_lich("51K-999.99") is False
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt lịch trùng"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_sac_hoan_tac_va_lam_lai_nhieu_buoc():
    """Kiểm tra chuỗi đặt lịch, hủy lịch ở đầu/giữa/cuối, hoàn tác hết và làm lại hết."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác hủy 51K-222.22 -> khôi phục đúng vị trí giữa
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Hoàn tác đặt 51K-333.33
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Làm lại đặt 51K-333.33 và làm lại hủy 51K-222.22
    assert lich.lam_lai() == "51K-333.33"
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    """Kiểm tra thao tác mới sau khi hoàn tác sẽ xóa sạch ngăn xếp làm lại."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thực hiện thao tác mới thay vì làm lại
    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-444.44"]
