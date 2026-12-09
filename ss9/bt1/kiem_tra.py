"""Kiểm tra các trường hợp chính của bài 1 và chạy thử menu."""

import unittest
from unittest.mock import patch
from io import StringIO

from dat_coc import PreorderList, make_list, to_text, is_valid_code
import main


class TestPreorderList(unittest.TestCase):
    def setUp(self):
        self.ds = PreorderList(make_list())

    def test_mau_va_tail(self):
        self.assertEqual(self.ds.count(), 5)
        self.assertEqual(self.ds.tail.value, "KH105")
        self.assertIsNone(self.ds.tail.next)

    def test_them_cuoi_va_chen_cuoi(self):
        self.ds.append("KH106")
        self.ds.insert_at(7, "KH107")
        self.assertEqual(self.ds.tail.value, "KH107")
        self.assertEqual(to_text(self.ds.head),
                         "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> KH106 -> KH107 -> None")

    def test_chen_dau_giua_va_huy_cuoi(self):
        self.ds.insert_at(1, "KH200")
        self.ds.insert_at(3, "KH201")
        self.assertEqual(self.ds.head.value, "KH200")
        self.assertEqual(self.ds.get(3).value, "KH201")
        self.ds.remove_at(self.ds.count())
        self.assertEqual(self.ds.tail.value, "KH104")
        self.assertIsNone(self.ds.tail.next)

    def test_xoa_node_duy_nhat(self):
        self.ds = PreorderList()
        self.ds.insert_at(1, "KH111")
        self.assertEqual(self.ds.remove_at(1), "KH111")
        self.assertIsNone(self.ds.head)
        self.assertIsNone(self.ds.tail)

    def test_trang_cuoi_va_ma(self):
        self.assertEqual(self.ds.page(4), [(4, "KH104"), (5, "KH105")])
        self.assertTrue(is_valid_code("KH106"))
        self.assertFalse(is_valid_code("kh6"))

    def test_menu_chay_va_thong_bao(self):
        du_lieu = "1\n1\n2\nkh106\n2\nabc\n5\n"
        with patch("builtins.input", side_effect=du_lieu.splitlines()):
            output = StringIO()
            with patch("sys.stdout", output):
                main.main()
        noi_dung = output.getvalue()
        self.assertIn("Tổng: 5 khách", noi_dung)
        self.assertIn("Đã nhận cọc của KH106, vị trí 6.", noi_dung)
        self.assertIn("Mã khách không hợp lệ.", noi_dung)
        self.assertIn("Đã thoát chương trình.", noi_dung)


if __name__ == "__main__":
    unittest.main()
