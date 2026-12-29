from doi_chieu_ghep import brute, is_valid, cross_check, find_hash, adjacent_only


CASES = [
    ([], 500),
    ([480], 960),
    ([480, 480], 960),
    ([150, 320, 480, 250, 600, 410], 730),
    ([400, 100, 500, 200], 600),
    ([100, 500, 300, 400], 500),
]


def test_brute_requires_two_distinct_indices():
    assert brute([480], 960) is None
    assert brute([480, 480], 960) == (0, 1)


def test_is_valid_accepts_any_valid_pair():
    prices = [400, 100, 500, 200]
    assert is_valid(prices, 600, (0, 3))
    assert is_valid(prices, 600, (1, 2))


def test_is_valid_rejects_reverse_and_same_index():
    assert not is_valid([100, 400], 500, (1, 0))
    assert not is_valid([250], 500, (0, 0))


def test_none_is_valid_only_when_no_solution():
    assert is_valid([], 500, None)
    assert not is_valid([100, 400], 500, None)
    assert not is_valid([], 500, (0, 1))


def test_cross_check_expected_functions():
    assert cross_check(find_hash, CASES) == []
    assert cross_check(adjacent_only, CASES) == [6]
