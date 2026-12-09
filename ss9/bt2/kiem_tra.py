"""Bộ kiểm tra các thao tác danh sách liên kết đôi."""

import unittest
from unittest.mock import patch
from io import StringIO

from lich_su_xem import DNode, WatchHistory, make_history, to_text, is_valid_title
import main


class TestWatchHistory(unittest.TestCase):
    def setUp(self):
        self.history = WatchHistory(make_history())

    def assert_links(self):
        current = self.history.head
        previous = None
        forward = []
        while current is not None:
            self.assertIs(current.prev, previous)
            forward.append(current.value)
            previous = current
            current = current.next
        self.assertIs(previous, self.history.tail)
        if self.history.head is not None:
            self.assertIsNone(self.history.head.prev)
        if self.history.tail is not None:
            self.assertIsNone(self.history.tail.next)

        current = self.history.tail
        backward = []
        following = None
        while current is not None:
            self.assertIs(current.next, following)
            backward.append(current.value)
            following = current
            current = current.prev
        self.assertEqual(forward, list(reversed(backward)))
        self.assertEqual(len(forward), self.history.size)

    def test_mau_hai_chieu(self):
        self.assertEqual(self.history.size, 4)
        self.assertEqual(self.history.to_text_backward(),
                         "Hoạt hình Thỏ con -> Trận cầu đỉnh cao -> Bếp nhà mình tập 3 -> Hành trình biển xanh -> None")
        self.assert_links()

    def test_them_xoa_hai_dau(self):
        self.history.add_first("Phim cũ")
        self.history.add_last("Phim mới")
        self.assert_links()
        self.assertEqual(self.history.remove_first(), "Phim cũ")
        self.assertEqual(self.history.remove_last(), "Phim mới")
        self.assert_links()

    def test_node_duy_nhat(self):
        history = WatchHistory()
        history.add_first("Một phim")
        self.assertEqual(history.remove_last(), "Một phim")
        self.assertIsNone(history.head)
        self.assertIsNone(history.tail)
        self.assertEqual(history.size, 0)
        history.add_last("Phim khác")
        self.assertEqual(history.remove_first(), "Phim khác")
        self.assertIsNone(history.head)
        self.assertIsNone(history.tail)
        self.assertEqual(history.size, 0)

    def test_gioi_han_sau_bay_phim(self):
        for i in range(3):
            self.history.add_watched(f"Phim thêm {i}")
        self.assertEqual(self.history.size, 6)
        self.assertEqual(self.history.head.value, "Bếp nhà mình tập 3")
        self.assert_links()

    def test_nhap_muc_cu_va_day(self):
        for i in range(2):
            self.history.add_watched(f"Phim mới {i}")
        self.assertEqual(self.history.size, 6)
        self.assertFalse(self.history.import_old("Mục cũ"))
        self.assertEqual(self.history.size, 6)
        self.assertTrue(is_valid_title("Tên phim"))
        self.assertFalse(is_valid_title(" "))

    def test_rong_va_menu(self):
        history = WatchHistory()
        with self.assertRaisesRegex(IndexError, "danh sách rỗng, không có phần tử để xóa"):
            history.remove_first()
        with self.assertRaisesRegex(IndexError, "danh sách rỗng, không có phần tử để xóa"):
            history.remove_last()

        du_lieu = "1\n1\n2\nKý sự Tây Bắc\n5\n"
        with patch("builtins.input", side_effect=du_lieu.splitlines()):
            output = StringIO()
            with patch("sys.stdout", output):
                main.main()
        noi_dung = output.getvalue()
        self.assertIn("4 mục", noi_dung)
        self.assertIn("Đã ghi Ký sự Tây Bắc vào lịch sử.", noi_dung)
        self.assertIn("Đã thoát chương trình.", noi_dung)


if __name__ == "__main__":
    unittest.main()
