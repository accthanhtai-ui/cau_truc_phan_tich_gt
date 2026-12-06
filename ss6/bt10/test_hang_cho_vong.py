import pytest
from hang_cho_vong import KitchenQueue


def test_invalid_capacity():
    with pytest.raises(ValueError, match="Sức chứa phải là số nguyên dương"):
        KitchenQueue(0)


def test_full_and_empty():
    q = KitchenQueue(2)
    assert q.dequeue() is None
    assert [q.enqueue(x) for x in ["A", "B", "C"]] == [True, True, False]
    assert q.to_list() == ["A", "B"]


def test_wraparound_order():
    q = KitchenQueue(3)
    for x in ["A", "B", "C"]:
        assert q.enqueue(x)
    assert q.dequeue() == "A"
    assert q.dequeue() == "B"
    assert q.enqueue("D")
    assert q.enqueue("E")
    assert q.to_list() == ["C", "D", "E"]


def test_capacity_one_and_clear_references():
    q = KitchenQueue(1)
    assert q.enqueue("A")
    assert q.dequeue() == "A"
    assert q._data == [None]
    assert q.enqueue("B")
    assert q.dequeue() == "B"
    assert q._data == [None]


def test_peek_and_size():
    q = KitchenQueue(2)
    assert q.peek() is None
    q.enqueue("GF1")
    assert q.peek() == "GF1"
    assert q.size() == 1


def test_fixed_storage_and_no_growth():
    q = KitchenQueue(3)
    original_id = id(q._data)
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert not q.enqueue("D")
    q.dequeue()
    q.enqueue("D")
    assert id(q._data) == original_id
    assert len(q._data) == 3


def test_many_operations():
    q = KitchenQueue(50)
    for i in range(200000):
        assert q.enqueue(f"GF{i}")
        if q.is_full():
            q.dequeue()
    assert q.size() <= 50


def test_to_list_is_fifo():
    q = KitchenQueue(4)
    for x in ["1", "2", "3"]:
        q.enqueue(x)
    q.dequeue()
    q.enqueue("4")
    assert q.to_list() == ["2", "3", "4"]
