import pytest

from phong_do import make_data, count, growth, recommend


def test_reproducible_and_expected_recommendation():
    assert make_data("xáo trộn", 5) == make_data("xáo trộn", 5)
    assert recommend(100) == (
        "xáo trộn: 4950 / 4830 / 2388 -> Insertion\n"
        "gần xếp xong: 4950 / 294 / 104 -> Insertion\n"
        "đã xếp: 4950 / 99 / 99 -> Bubble hoặc Insertion\n"
        "xếp ngược: 4950 / 4950 / 4950 -> như nhau"
    )


def test_count_does_not_mutate_input():
    data = [988, 213, 11, 533, 753]
    original = data[:]
    assert count("bubble", data) == 9
    assert data == original
    count("selection", data)
    count("bubble", data)
    assert data == original


def test_invalid_names():
    with pytest.raises(ValueError, match="^Thuật toán không hợp lệ: heap$"):
        count("heap", [3, 1, 2])
    with pytest.raises(ValueError, match="^Loại dữ liệu không hợp lệ: ngẫu nhiên$"):
        make_data("ngẫu nhiên", 5)


def test_ties_and_reverse_counts():
    assert count("bubble", make_data("đã xếp", 100)) == 99
    assert count("insertion", make_data("đã xếp", 100)) == 99
    assert count("selection", make_data("xếp ngược", 100)) == 4950
    assert count("bubble", make_data("xếp ngược", 100)) == 4950
    assert count("insertion", make_data("xếp ngược", 100)) == 4950


def test_small_data_and_growth():
    assert count("selection", []) == 0
    assert count("bubble", [7]) == 0
    assert count("insertion", []) == 0
    assert growth("insertion", "đã xếp", 1) == "Không đủ dữ liệu"


def test_manual_three_element_counts():
    data = [13, 10, 14]
    assert count("selection", data) == 3
    assert count("bubble", data) == 3
    assert count("insertion", data) == 2
    assert data == [13, 10, 14]
