"""Kiểm thử tự động BT1: hàm nghiệp vụ và CLI."""
import subprocess
import sys
import unittest
from pathlib import Path

from loc_gia import (
    make_catalog, check_price, filter_range, filter_below, filter_from,
    suggest_budget, add_product
)


class TestPriceFilter(unittest.TestCase):
    def setUp(self):
        self.catalog = make_catalog()

    def test_range_inclusive_and_empty(self):
        self.assertEqual(len(filter_range(self.catalog, 3_990_000, 8_990_000)), 5)
        self.assertEqual(filter_range(self.catalog, 4_000_000, 4_100_000), [])
        with self.assertRaisesRegex(ValueError, "Khoảng giá không hợp lệ"):
            filter_range(self.catalog, 9_000_000, 3_000_000)

    def test_below_and_from(self):
        self.assertEqual(len(filter_below(self.catalog, 3_990_000)), 1)
        self.assertEqual(len(filter_from(self.catalog, 3_990_000)), 7)

    def test_budget_edges(self):
        self.assertEqual(suggest_budget([], 100), (None, None))
        self.assertIsNone(suggest_budget(self.catalog, 1)[0])
        self.assertIsNone(suggest_budget(self.catalog, 200_000_000)[1])

    def test_add_and_validation(self):
        position = add_product(self.catalog, 3_990_000, "NK1009", "Máy hút bụi")
        self.assertEqual(position, 4)
        self.assertEqual([p[1] for p in self.catalog[1:4]], ["NK1002", "NK1005", "NK1009"])
        with self.assertRaisesRegex(ValueError, "Mã sản phẩm đã có"):
            add_product(self.catalog, 1, "NK1009", "Tên hợp lệ")
        with self.assertRaisesRegex(ValueError, "Mã sản phẩm phải có dạng"):
            add_product(self.catalog, 1, "NK12", "Tên hợp lệ")
        with self.assertRaisesRegex(ValueError, "Tên sản phẩm phải có"):
            add_product(self.catalog, 1, "NK1010", "")

    def test_price_parser(self):
        self.assertEqual(check_price("3.990.000"), 3_990_000)
        with self.assertRaises(ValueError):
            check_price("200.000.001")

    def test_cli(self):
        script = "\n".join([
            "1", "2", "1", "3990000", "8990000", "4",
            "2", "1", "9000000", "3000000", "4",
            "2", "9", "4",
            "4", "3990000", "NK1009", "Máy hút bụi",
            "4", "3990000", "NK1009", "Tên trùng",
            "5"
        ]) + "\n"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("main.py"))],
            input=script, text=True, capture_output=True, timeout=10
        )
        output = result.stdout
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected in [
            "Có 8 sản phẩm",
            "Có 5 sản phẩm",
            "Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ",
            "Lỗi: Lựa chọn lọc phải từ 1 đến 4",
            "Đã thêm NK1009 ở vị trí 4",
            "Lỗi: Mã sản phẩm đã có: NK1009",
        ]:
            self.assertIn(expected, output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
