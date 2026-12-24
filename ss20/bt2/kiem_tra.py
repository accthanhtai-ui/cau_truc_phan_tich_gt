"""Kiểm tra tự động BT2: bốn nhóm kiểm tra, gồm chạy CLI bằng stdin."""
import subprocess
import sys
import unittest
from pathlib import Path

from bang_ke import make_offices, merge_two, merge_all, add_parcel, filter_time_range

ROOT = Path(__file__).resolve().parent


class TestViettelPost(unittest.TestCase):
    def test_1_merge_order_and_comparison_counts(self):
        offices = make_offices()
        manifest, count = merge_all(offices)
        self.assertEqual(count, 11)
        self.assertEqual([code for time_text, code in manifest],
                         ["VP1001", "VP1002", "VP1006", "VP1003",
                          "VP1005", "VP1007", "VP1004", "VP1008"])
        self.assertEqual(merge_all([]), ([], 0))
        self.assertEqual(merge_all([("Rỗng", [])]), ([], 0))
        one = [("07:00", "VP9999")]
        merged, comparisons = merge_all([("Một", one)])
        self.assertEqual(merged, one)
        self.assertIsNot(merged, one)
        self.assertEqual(comparisons, 0)

    def test_2_stability_and_no_mutation(self):
        offices = make_offices()
        snapshot = [(name, parcels[:]) for name, parcels in offices]
        manifest, _ = merge_all(offices)
        same_time = [code for time_text, code in manifest if time_text == "07:10"]
        self.assertEqual(same_time, ["VP1001", "VP1002"])
        self.assertEqual(offices, snapshot)
        left = [("07:10", "VP1")]
        right = [("07:10", "VP2")]
        merged, count = merge_two(left, right)
        self.assertEqual([x[1] for x in merged], ["VP1", "VP2"])
        self.assertEqual(count, 1)
        self.assertEqual(left, [("07:10", "VP1")])

    def test_3_add_parcel_validation_order_and_filter(self):
        offices = make_offices()
        self.assertEqual(add_parcel(offices, 9, "bad", "xx"),
                         (False, "Bưu cục phải từ 1 đến 3"))
        self.assertEqual(add_parcel(offices, 1, "bad", "xx"),
                         (False, "Mã bưu phẩm phải có dạng VP và 4 chữ số"))
        self.assertEqual(add_parcel(offices, 1, "vp1001", "12:00"),
                         (False, "Mã bưu phẩm đã có: VP1001"))
        self.assertEqual(add_parcel(offices, 1, "VP1999", "05:59"),
                         (False, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"))
        self.assertEqual(add_parcel(offices, 3, "VP1999", "11:00"),
                         (False, "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)"))
        self.assertEqual(add_parcel(offices, 2, "vp1999", "09:30"),
                         (True, "Đã nhận VP1999 tại bưu cục Hà Đông"))
        manifest, _ = merge_all(offices)
        selected = filter_time_range(manifest, "07:10", "08:00")
        self.assertEqual([x[1] for x in selected], ["VP1001", "VP1002", "VP1006"])
        self.assertEqual(filter_time_range(manifest, "20:00", "21:00"), [])
        with self.assertRaisesRegex(ValueError, "Giờ bắt đầu không được muộn hơn giờ kết thúc"):
            filter_time_range(manifest, "12:00", "11:00")

    def test_4_cli_messages_and_recovery(self):
        commands = "\n".join([
            "2", "9", "bad", "xx",          # sai bưu cục được ưu tiên
            "2", "1", "bad", "xx",          # sai mã
            "2", "1", "VP1001", "12:00",    # mã trùng
            "2", "3", "VP1999", "11:00",    # giờ nhỏ hơn phần tử cuối
            "2", "2", "VP1999", "09:30",    # hợp lệ
            "4", "20:00", "19:00",          # khoảng ngược
            "9",                            # menu sai
            "5", ""
        ])
        result = subprocess.run(
            [sys.executable, str(ROOT / "main.py")],
            input=commands, text=True, capture_output=True, cwd=ROOT, timeout=10
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        for expected in [
            "Lỗi: Bưu cục phải từ 1 đến 3",
            "Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số",
            "Lỗi: Mã bưu phẩm đã có: VP1001",
            "Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)",
            "Đã nhận VP1999 tại bưu cục Hà Đông",
            "Lỗi: khung giờ ngược: Giờ bắt đầu không được muộn hơn giờ kết thúc",
            "Lỗi: Chức năng phải là 1, 2, 3, 4 hoặc 5",
        ]:
            self.assertIn(expected, result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
