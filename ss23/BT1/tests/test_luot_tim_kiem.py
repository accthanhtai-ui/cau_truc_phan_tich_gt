import pytest
from luot_tim_kiem import window_sums, moving_average, average_line


def test_window_sums_k3():
    assert window_sums([40, 55, 70, 120, 90, 60, 30, 85], 3) == [165, 245, 280, 270, 180, 175]


def test_k1_and_k_equal_n():
    counts = [40, 55, 70]
    assert window_sums(counts, 1) == counts
    assert window_sums(counts, 3) == [165]


def test_k_greater_than_n_and_empty():
    assert window_sums([1, 2, 3], 4) == []
    assert window_sums([], 1) == []


def test_k_zero_or_negative():
    with pytest.raises(ValueError, match="k phải lớn hơn 0"):
        window_sums([1, 2], 0)
    with pytest.raises(ValueError, match="k phải lớn hơn 0"):
        window_sums([1, 2], -1)


def test_moving_average():
    assert moving_average([40, 55, 70, 120, 90, 60, 30, 85], 3) == pytest.approx(
        [55.0, 81.6666667, 93.3333333, 90.0, 60.0, 58.3333333]
    )


def test_average_line():
    counts = [40, 55, 70, 120, 90, 60, 30, 85]
    assert average_line(counts, 9) == "TB 9 giờ: (không đủ dữ liệu)"
    assert average_line(counts, 8) == "TB 8 giờ: 68.8"
