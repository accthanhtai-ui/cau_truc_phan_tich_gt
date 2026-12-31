from do_hieu_nang import measure


class FakeClock:
    def __init__(self):
        self.t = 0.0

    def now(self):
        return self.t

    def spend(self, seconds):
        self.t += seconds


def test_repeat_one():
    clock = FakeClock()
    calls = []
    rows = measure(lambda data: (calls.append(data), clock.spend(0.003)),
                   lambda n: [n], [10], repeat=1, clock=clock.now)
    assert rows == [(10, 3.0)]
    assert len(calls) == 1


def test_empty_sizes():
    calls = []
    rows = measure(lambda data: calls.append(data), lambda n: calls.append(n),
                   [], clock=lambda: 0.0)
    assert rows == []
    assert calls == []


def test_slowest_first_keeps_fastest():
    clock = FakeClock()
    durations = iter([0.009, 0.002, 0.004])
    def func(data):
        clock.spend(next(durations))
    rows = measure(func, lambda n: [n], [1], repeat=3, clock=clock.now)
    assert rows == [(1, 2.0)]


def test_slowest_last_keeps_fastest():
    clock = FakeClock()
    durations = iter([0.002, 0.004, 0.009])
    def func(data):
        clock.spend(next(durations))
    rows = measure(func, lambda n: [n], [1], repeat=3, clock=clock.now)
    assert rows == [(1, 2.0)]


def test_slow_make_input_is_outside_timing():
    clock = FakeClock()
    created = []
    def make_input(n):
        created.append(n)
        clock.spend(10.0)
        return [n]
    def func(data):
        clock.spend(0.001)
    rows = measure(func, make_input, [5], repeat=2, clock=clock.now)
    assert abs(rows[0][1] - 1.0) < 1e-9
    assert created == [5]


def test_make_input_called_once_per_size():
    clock = FakeClock()
    created = []
    rows = measure(lambda data: clock.spend(0.001),
                   lambda n: (created.append(n) or [n]),
                   [1, 2, 3], repeat=5, clock=clock.now)
    assert [n for n, _ in rows] == [1, 2, 3]
    assert created == [1, 2, 3]


def test_seconds_converted_to_milliseconds():
    clock = FakeClock()
    rows = measure(lambda data: clock.spend(0.002),
                   lambda n: [n], [1000], repeat=5, clock=clock.now)
    assert rows == [(1000, 2.0)]
