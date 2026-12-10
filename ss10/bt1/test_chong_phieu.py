import pytest
from chong_phieu import SlipStack


def test_chong_mot_phieu():
    slips = SlipStack()
    slips.push("PX01")
    assert slips.peek() == "PX01"
    assert slips.pop() == "PX01"
    assert slips.is_empty()
    assert slips.size() == 0


def test_pop_tren_chong_rong():
    slips = SlipStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        slips.pop()


def test_push_sau_khi_pop_het():
    slips = SlipStack()
    slips.push("PX01")
    assert slips.pop() == "PX01"
    slips.push("PX02")
    assert slips.peek() == "PX02"
    assert slips.pop() == "PX02"
    assert slips.size() == 0


def test_peek_hai_lan_lien_tiep():
    slips = SlipStack()
    slips.push("PX01")
    slips.push("PX02")
    assert slips.peek() == "PX02"
    assert slips.peek() == "PX02"
    assert slips.size() == 2
