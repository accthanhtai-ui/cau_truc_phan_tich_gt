import unittest
from dinh_dang_tien import format_money, receipt_line


class TestFormatMoney(unittest.TestCase):
    def test_regular_and_zero(self):
        cases = {
            0: "0", 7: "7", 950: "950", 1000: "1.000",
            1005: "1.005", 45000: "45.000",
            1234567: "1.234.567", 1000005: "1.000.005",
            2500000000: "2.500.000.000"
        }
        for amount, expected in cases.items():
            with self.subTest(amount=amount):
                self.assertEqual(format_money(amount), expected)

    def test_negative(self):
        self.assertEqual(format_money(-1500000), "-1.500.000")
        self.assertEqual(format_money(-999), "-999")

    def test_receipt_name_cleanup(self):
        self.assertEqual(
            receipt_line("  Nguyễn   Văn An  ", 1005000),
            "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"
        )

    def test_empty_name(self):
        self.assertEqual(
            receipt_line("   ", 20000),
            "Chuyển tiền cho Không rõ người nhận: 20.000đ"
        )

    def test_large_and_group_zeroes(self):
        self.assertEqual(format_money(1000000000000000000000),
                         "1.000.000.000.000.000.000.000")


if __name__ == "__main__":
    unittest.main(verbosity=2)
