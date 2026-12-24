"""Kiểm tra tự động BT1: bốn nhóm kiểm tra, gồm chạy CLI bằng stdin."""
import subprocess
import sys
import unittest
from pathlib import Path

from suat_chieu import make_shows, sort_shows, available_shows, book_ticket

ROOT = Path(__file__).resolve().parent


class TestCGV(unittest.TestCase):
    def test_1_sorting_and_tuple_keys(self):
        shows = make_shows()
        original = [row[:] for row in shows]
        self.assertEqual([x[0] for x in sort_shows(shows, 1)],
                         ["S02", "S03", "S05", "S06", "S01", "S04"])
        self.assertEqual([x[0] for x in sort_shows(shows, 2)],
                         ["S02", "S05", "S03", "S06", "S01", "S04"])
        self.assertEqual([x[0] for x in sort_shows(shows, 3)],
                         ["S02", "S05", "S03", "S01", "S06", "S04"])
        self.assertEqual(shows, original)
        self.assertIsNot(sort_shows(shows, 1), shows)
        with self.assertRaisesRegex(ValueError, "Tiêu chí phải là 1, 2 hoặc 3"):
            sort_shows(shows, 5)

    def test_2_booking_and_errors(self):
        shows = make_shows()
        self.assertEqual(book_ticket(shows, "s05", 80),
                         (True, "Đã đặt vé suất S05, còn 0 ghế"))
        self.assertEqual(book_ticket(shows, "S05", 1),
                         (False, "Suất S05 đã hết vé"))
        self.assertEqual(book_ticket(shows, "S99", 1),
                         (False, "Không có suất S99"))
        self.assertEqual(book_ticket(shows, "S02", 121),
                         (False, "Số vé phải từ 1 đến 120"))
        self.assertEqual(book_ticket(shows, "S02", 0),
                         (False, "Số vé phải từ 1 đến 120"))

    def test_3_available_shows_and_zero_seats(self):
        shows = make_shows()
        self.assertEqual([x[0] for x in available_shows(shows)],
                         ["S02", "S03", "S05", "S06", "S01"])
        book_ticket(shows, "S02", 120)
        self.assertNotIn("S02", [x[0] for x in available_shows(shows)])
        self.assertEqual(shows[3][4], 0)

    def test_4_cli_messages_and_recovery(self):
        commands = "\n".join([
            "1", "5",             # tiêu chí sai
            "2", "S99", "1",     # mã không tồn tại
            "2", "S04", "1",     # hết vé
            "2", "S05", "81",    # đặt quá số ghế
            "2", "S05", "80",    # đặt hợp lệ
            "9",                 # menu sai
            "4", ""
        ])
        result = subprocess.run(
            [sys.executable, str(ROOT / "main.py")],
            input=commands, text=True, capture_output=True, cwd=ROOT, timeout=10
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        for expected in [
            "Lỗi: Tiêu chí phải là 1, 2 hoặc 3",
            "Lỗi: Không có suất S99",
            "Lỗi: Suất S04 đã hết vé",
            "Lỗi: Số vé phải từ 1 đến 80",
            "Đã đặt vé suất S05, còn 0 ghế",
            "Lỗi: Chức năng phải là 1, 2, 3 hoặc 4",
        ]:
            self.assertIn(expected, result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
