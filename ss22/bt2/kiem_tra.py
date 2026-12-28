"""Kiểm thử tự động BT2: hàm nghiệp vụ và CLI."""
import subprocess
import sys
import unittest
from pathlib import Path

from cuoc_taxi import (
    LIMITS, tier_of, parse_distance, calculate_fare, calculate_many
)


class TestVinasunFare(unittest.TestCase):
    def test_tiers_at_boundaries(self):
        self.assertEqual([tier_of(x) for x in (10, 11, 100, 101, 300, 301)],
                         [1, 2, 2, 3, 3, 4])

    def test_distance_validation(self):
        self.assertEqual(parse_distance("12.5"), 125)
        for bad in ("0", "1000", "12.55", "1,5", "5.", "abc"):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, "Quãng đường phải từ"):
                    parse_distance(bad)

    def test_progressive_fare(self):
        self.assertEqual(calculate_fare(125, 4), (3, 188200))
        self.assertEqual(calculate_fare(100, 4), (2, 154200))
        self.assertEqual(calculate_fare(101, 4), (3, 155560))

    def test_many_all_or_nothing(self):
        results = calculate_many("12.5; 0.8; 31", 4)
        self.assertEqual(len(results), 3)
        with self.assertRaisesRegex(ValueError, "Chuyến thứ 2:"):
            calculate_many("12.5; 0; 31", 4)
        with self.assertRaisesRegex(ValueError, "Chưa nhập chuyến nào"):
            calculate_many("  ", 4)

    def test_cli(self):
        script = "\n".join([
            "1", "3", "12.5", "3", "10",
            "3", "12.55", "4", "12.5; 0.8; 31",
            "4", "12.5; 0; 31", "4", "  ",
            "2", "9", "2", "7", "1", "5"
        ]) + "\n"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("main.py"))],
            input=script, text=True, capture_output=True, timeout=10
        )
        output = result.stdout
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected in [
            "188.200đ", "10.0 km | bậc 2 | 154.200đ",
            "Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân",
            "Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân",
            "Lỗi: Chưa nhập chuyến nào",
            "Lỗi: Loại xe phải là 4 hoặc 7",
            "Đang tính cho xe 7 chỗ",
        ]:
            self.assertIn(expected, output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
