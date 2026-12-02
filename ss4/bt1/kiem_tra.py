import unittest
from li_xi import route_count


class TestRouteCount(unittest.TestCase):
    def test_known_results(self):
        expected = {0: 1, 1: 1, 2: 2, 5: 8, 10: 89,
                    40: 165580141, 80: 37889062373143906}
        for cells, result in expected.items():
            with self.subTest(cells=cells):
                self.assertEqual(route_count(cells), result)

    def test_negative_cells(self):
        self.assertEqual(route_count(-1), 0)
        self.assertEqual(route_count(-10), 0)

    def test_fast_large_input(self):
        self.assertEqual(route_count(80), 37889062373143906)


if __name__ == "__main__":
    unittest.main(verbosity=2)
