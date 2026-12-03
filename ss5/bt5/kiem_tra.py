"""Bảy nhóm kiểm tra cho bài 5, có kiểm tra chạy CLI."""
import unittest
import subprocess
import sys
from vi_dien_tu import make_txs, make_big_txs, net_rec, net_loop
from vi_dien_tu import largest_spend, balance, add_tx, recursion_fails, benchmark


class TestViDienTu(unittest.TestCase):
    def test_1_sample_balance(self):
        txs = make_txs()
        self.assertEqual(net_rec(txs), 411000)
        self.assertEqual(net_loop(txs), 411000)

    def test_2_largest_spend(self):
        self.assertEqual(largest_spend(make_txs())[0], "ZP003")
        self.assertIsNone(largest_spend([["ZP001", "NAP", 100]]))

    def test_3_switch_method(self):
        self.assertEqual(balance(make_txs())[1], "đệ quy")
        self.assertEqual(balance(make_big_txs(501))[1], "vòng lặp")

    def test_4_no_slice_recursive(self):
        txs = make_big_txs(30)
        self.assertEqual(net_rec(txs), net_loop(txs))

    def test_5_add_and_insufficient_balance(self):
        txs = make_txs()
        ok, _ = add_tx(txs, "CHI", 411000)
        self.assertTrue(ok)
        ok, message = add_tx(txs, "CHI", 1)
        self.assertFalse(ok)
        self.assertIn("Số dư không đủ", message)

    def test_6_recursion_and_benchmark(self):
        self.assertTrue(recursion_fails(5000))
        self.assertEqual([row[0] for row in benchmark()], [200, 400, 800])

    def test_7_run_main(self):
        result = subprocess.run(
            [sys.executable, "main.py"],
            input="1\n2\nchi\n150000\n2\nCHI\n999999\nx\n5\n",
            text=True, capture_output=True, timeout=15
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Số dư: 411.000đ (tính bằng đệ quy, 6 giao dịch)", result.stdout)
        self.assertIn("Đã ghi ZP007. Số dư: 261.000đ", result.stdout)
        self.assertIn("Lỗi: Số dư không đủ: còn 261.000đ", result.stdout)
        self.assertIn("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", result.stdout)


if __name__ == "__main__":
    unittest.main()
