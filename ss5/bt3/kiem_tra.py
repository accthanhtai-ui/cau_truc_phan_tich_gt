"""Bảy nhóm kiểm tra cho bài 3, có kiểm tra chạy CLI."""
import unittest
import subprocess
import sys
from van_don import clean, luhn_sum, make_code, is_valid_format, is_valid_code
from van_don import invalid_codes, receive, make_parcels


class TestVanDon(unittest.TestCase):
    def test_1_clean(self):
        self.assertEqual(clean("jt 8402-1937-52"), "JT8402193752")
        self.assertEqual(clean(""), "")

    def test_2_luhn(self):
        self.assertEqual(luhn_sum("8402193752", False), 40)

    def test_3_format_and_checksum(self):
        self.assertTrue(is_valid_format("JT8402193752"))
        self.assertFalse(is_valid_format("JT123"))
        self.assertTrue(is_valid_code("JT8402193752"))
        self.assertFalse(is_valid_code("JT8402193753"))

    def test_4_create_code(self):
        self.assertEqual(make_code("260455901"), "JT2604559019")
        self.assertIsNone(make_code("123"))

    def test_5_invalid_batch(self):
        self.assertEqual(
            invalid_codes(["JT8402193752", "JT8402193753", "bad"]),
            ["JT8402193753", "BAD"]
        )
        self.assertEqual(invalid_codes([]), [])

    def test_6_receive_and_duplicates(self):
        parcels = []
        ok, _ = receive(parcels, "JT8402193752", "Nguyen A")
        self.assertTrue(ok)
        ok, message = receive(parcels, "JT8402193752", "Nguyen B")
        self.assertFalse(ok)
        self.assertIn("đã được nhận", message)
        self.assertEqual(len(make_parcels()), 3)

    def test_7_run_main(self):
        result = subprocess.run(
            [sys.executable, "main.py"],
            input="1\n1\njt 8402-1937-52\n1\n1\nJT8402193753\n1\n2\n260455901\n3\nbad,JT8402193752\nx\n5\n",
            text=True, capture_output=True, timeout=10
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Mã JT8402193752 hợp lệ.", result.stdout)
        self.assertIn("Mã JT8402193753 sai chữ số kiểm tra.", result.stdout)
        self.assertIn("Mã đầy đủ: JT2604559019", result.stdout)
        self.assertIn("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", result.stdout)


if __name__ == "__main__":
    unittest.main()
