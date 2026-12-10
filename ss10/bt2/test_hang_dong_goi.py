import pytest
from hang_dong_goi import PackingQueue


def test_hang_mot_don():
    q = PackingQueue()
    q.enqueue("TK101")
    assert q.peek() == "TK101"
    assert q.dequeue() == "TK101"
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None


def test_lay_het_roi_them_lai():
    q = PackingQueue()
    q.enqueue("TK101")
    assert q.dequeue() == "TK101"
    q.enqueue("TK102")
    assert q.peek() == "TK102"
    assert q.dequeue() == "TK102"
    assert q.size() == 0


def test_peek_khi_rong():
    q = PackingQueue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.peek()


def test_them_xen_ke_lay():
    q = PackingQueue()
    q.enqueue("TK101")
    q.enqueue("TK102")
    assert q.dequeue() == "TK101"
    q.enqueue("TK103")
    assert q.dequeue() == "TK102"
    assert q.dequeue() == "TK103"
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
