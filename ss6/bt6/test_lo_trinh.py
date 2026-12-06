import pytest
from lo_trinh import Route


def test_empty_route():
    r = Route()
    r.insert(0, "A")
    assert r.stops() == ["A"]


def test_insert_when_full():
    r = Route()
    r.append("A")
    r.insert(0, "B")
    assert r.stops() == ["B", "A"]
    assert r._capacity >= 2


def test_negative_index():
    r = Route()
    for x in ["A", "B", "C"]:
        r.append(x)
    r.insert(-1, "X")
    assert r.stops() == ["A", "B", "X", "C"]


def test_index_beyond_end():
    r = Route()
    for x in ["A", "B"]:
        r.append(x)
    r.insert(99, "Z")
    assert r.stops() == ["A", "B", "Z"]
