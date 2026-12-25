"""Kiểm thử tự động cho Viettel Post Manifest CLI."""

import os
import subprocess
import sys
import unittest

from bang_ke import make_offices, merge_two, merge_all, receive_item, filter_by_time


class TestBangKe(unittest.TestCase):
    def test_01_merge_two_cung_gio_uu_tien_danh_sach_trai(self):
        left = [("07:10", "VP1001")]
        right = [("07:10", "VP1002")]
        result, comparisons = merge_two(left, right)
        self.assertEqual(result, [("07:10", "VP1001"), ("07:10", "VP1002")])
        self.assertEqual(comparisons, 1)

    def test_02_merge_all_va_khong_sua_du_lieu_goc(self):
        offices = make_offices()
        original = [office["items"][:] for office in offices]
        manifest, comparisons = merge_all(offices)
        self.assertEqual(len(manifest), 8)
        self.assertEqual(manifest[0], ("07:10", "VP1001"))
        self.assertEqual(manifest[1], ("07:10", "VP1002"))
        self.assertEqual([office["items"] for office in offices], original)
        self.assertEqual(comparisons, 11)

    def test_03_buu_cuc_rong_mot_buu_cuc_va_nhan_buu_pham(self):
        self.assertEqual(merge_all([]), ([], 0))
        empty_offices = [{"name": "Rỗng", "items": []}]
        self.assertEqual(merge_all(empty_offices), ([], 0))

        offices = [{"name": "Một nơi", "items": [("07:00", "VP9999")]}]
        manifest, comparisons = merge_all(offices)
        self.assertEqual(manifest, [("07:00", "VP9999")])
        self.assertIsNot(manifest, offices[0]["items"])
        self.assertEqual(comparisons, 0)

        offices = make_offices()
        self.assertEqual(receive_item(offices, 2, "vp1009", "09:30"),
                         (True, "Đã nhận VP1009 tại bưu cục Hà Đông"))
        self.assertEqual(receive_item(offices, 1, "VP1001", "12:00"),
                         (False, "Mã bưu phẩm đã có: VP1001"))
        self.assertEqual(receive_item(offices, 3, "VP1010", "11:00"),
                         (False, "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)"))

    def test_04_thu_tu_kiem_tra_loi_va_loc_khung_gio(self):
        offices = make_offices()
        self.assertEqual(receive_item(offices, 0, "sai", "abc"),
                         (False, "Bưu cục phải từ 1 đến 3"))
        self.assertEqual(receive_item(offices, 1, "sai", "abc"),
                         (False, "Mã bưu phẩm phải có dạng VP và 4 chữ số"))
        self.assertEqual(receive_item(offices, 1, "VP1001", "abc"),
                         (False, "Mã bưu phẩm đã có: VP1001"))
        self.assertEqual(receive_item(offices, 1, "VP9998", "abc"),
                         (False, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"))

        manifest, _ = merge_all(offices)
        result, error = filter_by_time(manifest, "07:10", "08:00")
        self.assertIsNone(error)
        self.assertEqual(result, [("07:10", "VP1001"), ("07:10", "VP1002"), ("08:00", "VP1006")])
        result, error = filter_by_time(manifest, "10:00", "08:00")
        self.assertIsNone(result)
        self.assertEqual(error, "Giờ bắt đầu không được muộn hơn giờ kết thúc")

    def test_05_hieu_nang_40000_buu_pham(self):
        offices = []
        code_number = 0
        for office_index in range(20):
            office_items = []
            for item_index in range(2000):
                minute_value = item_index
                hour = 6 + minute_value // 60
                minute = minute_value % 60
                received_time = f"{hour:02d}:{minute:02d}"
                office_items.append((received_time, f"VP{code_number % 10000:04d}"))
                code_number += 1
            offices.append({"name": f"Bưu cục {office_index + 1}", "items": office_items})

        manifest, comparisons = merge_all(offices)
        self.assertEqual(len(manifest), 40000)
        self.assertGreater(comparisons, 0)

    def test_06_chay_menu_va_kiem_tra_thong_bao(self):
        user_input = "\n".join([
            "1",
            "2", "2", "vp1009", "09:30",
            "2", "1", "VP1001", "12:00",
            "2", "3", "VP1010", "11:00",
            "2", "0", "sai", "abc",
            "3",
            "4", "10:00", "08:00",
            "4", "12:00", "13:00",
            "x",
            "5",
            "",
        ])
        process = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            encoding="utf-8",
            capture_output=True,
            timeout=10,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        output = process.stdout
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertIn("Đã nhận VP1009 tại bưu cục Hà Đông", output)
        self.assertIn("Lỗi: Mã bưu phẩm đã có: VP1001", output)
        self.assertIn("Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)", output)
        self.assertIn("Lỗi: Bưu cục phải từ 1 đến 3", output)
        self.assertIn("Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc", output)
        self.assertIn("Tổng 9 bưu phẩm", output)
        self.assertIn("Lỗi: Vui lòng chọn chức năng từ 1 đến 5", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
