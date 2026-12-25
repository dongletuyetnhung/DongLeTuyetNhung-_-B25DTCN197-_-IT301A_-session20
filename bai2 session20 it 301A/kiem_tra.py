"""Kiểm thử tự động cho Co.opmart Promo Board CLI."""

import subprocess
import sys
import os
import unittest

from khuyen_mai import (
    make_items,
    merge_sort_items,
    add_item,
    update_price,
    cheapest_items,
    is_valid_price,
)


class TestKhuyenMai(unittest.TestCase):
    def test_01_merge_sort_va_thu_tu_cung_gia(self):
        items = make_items()
        original = items[:]
        result = merge_sort_items(items)

        self.assertEqual(
            result,
            [
                ("Sữa tươi 1L", 32000),
                ("Bánh quy", 39000),
                ("Nước mắm 500ml", 39000),
                ("Dầu ăn 1L", 52000),
                ("Mì gói thùng", 105000),
                ("Gạo ST25 5kg", 165000),
            ],
        )
        self.assertEqual(items, original)

    def test_02_ban_sao_khi_co_mot_phan_tu(self):
        items = [("Táo", 20000)]
        result = merge_sort_items(items)
        self.assertEqual(result, items)
        self.assertIsNot(result, items)

    def test_03_them_doi_gia_va_du_lieu_sai(self):
        items = make_items()
        self.assertEqual(add_item(items, "  Trứng gà 10 quả ", 29000),
                         (True, "Đã thêm Trứng gà 10 quả"))
        self.assertEqual(add_item(items, "bánh quy", 30000),
                         (False, "Sản phẩm đã có: bánh quy"))
        self.assertEqual(add_item(items, "Muối", 500),
                         (False, "Giá phải là số nguyên từ 1000 đến 5000000"))
        self.assertEqual(add_item(items, "   ", 2000),
                         (False, "Tên sản phẩm không được để trống"))
        self.assertEqual(update_price(items, "BÁNH QUY", 45000),
                         (True, "Đã đổi giá Bánh quy: 39000 -> 45000"))
        self.assertEqual(update_price(items, "Không tồn tại", 20000),
                         (False, "Không có sản phẩm Không tồn tại"))
        for bad_price in (999, 5_000_001, 12.5, -1000, "abc", None, True):
            self.assertFalse(is_valid_price(bad_price))

    def test_04_k_san_pham_re_nhat(self):
        items = make_items()
        self.assertEqual(cheapest_items(items, 2),
                         [("Sữa tươi 1L", 32000), ("Bánh quy", 39000)])
        self.assertIsNone(cheapest_items(items, 0))
        self.assertIsNone(cheapest_items(items, 7))

    def test_05_hieu_nang_50000_san_pham(self):
        items = [(f"San pham {index:05}", 50000 - index % 1000)
                 for index in range(50000)]
        result = merge_sort_items(items)
        self.assertEqual(len(result), 50000)
        self.assertEqual(result[0][1], 49001)
        self.assertEqual(result[-1][1], 50000)

    def test_06_chay_menu_va_kiem_tra_thong_bao(self):
        # Chạy main.py như người dùng nhập lần lượt các lựa chọn.
        user_input = "\n".join([
            "1",
            "2", "Trứng gà 10 quả", "29000",
            "2", "bánh quy", "30000",
            "2", "Muối", "500",
            "2", "   ", "2000",
            "3", "Bánh quy", "45000",
            "3", "Không có", "20000",
            "4", "0",
            "4", "2",
            "abc",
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
        self.assertIn("Đã thêm Trứng gà 10 quả", output)
        self.assertIn("Lỗi: Sản phẩm đã có: bánh quy", output)
        self.assertIn("Lỗi: Giá phải là số nguyên từ 1000 đến 5000000", output)
        self.assertIn("Lỗi: Tên sản phẩm không được để trống", output)
        self.assertIn("Đã đổi giá Bánh quy: 39000 -> 45000", output)
        self.assertIn("Lỗi: Không có sản phẩm Không có", output)
        self.assertIn("Lỗi: Số sản phẩm phải từ 1 đến 7", output)
        self.assertIn("Đã thoát. Số sản phẩm: 7", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
