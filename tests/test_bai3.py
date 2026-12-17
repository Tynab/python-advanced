import tempfile
import unittest
from pathlib import Path

from bai_tap.bai3 import dinh_dang_mode, doc_giao_dich, tim_mode, tinh_tan_suat
from bai_tap.duong_dan import THU_MUC_DATA


class TestDocGiaoDich(unittest.TestCase):
    def _ghi(self, noi_dung):
        thu_muc = tempfile.TemporaryDirectory()
        self.addCleanup(thu_muc.cleanup)
        duong_dan = Path(thu_muc.name) / "du_lieu.csv"
        duong_dan.write_text(noi_dung, encoding="utf-8")
        return duong_dan

    def test_doc_dung_cot(self):
        duong_dan = self._ghi("City,Gender,Total,Rating\nTP HCM,Nam,10.5,7\n")
        (giao_dich,) = doc_giao_dich(duong_dan)
        self.assertEqual((giao_dich.thanh_pho, giao_dich.gioi_tinh), ("TP HCM", "Nam"))
        self.assertEqual((giao_dich.tong_tien, giao_dich.danh_gia), (10.5, 7.0))

    def test_bao_loi_ro_khi_gap_file_con_tro_lfs(self):
        duong_dan = self._ghi(
            "version https://git-lfs.github.com/spec/v1\noid sha256:abc\nsize 1\n"
        )
        with self.assertRaisesRegex(ValueError, "Git LFS"):
            doc_giao_dich(duong_dan)

    def test_file_rong(self):
        with self.assertRaises(ValueError):
            doc_giao_dich(self._ghi("City,Gender,Total,Rating\n"))

    def test_file_du_lieu_that_trong_repo(self):
        # Đảm bảo CSV trong repo là dữ liệu thật, không phải con trỏ Git LFS.
        giao_dich = doc_giao_dich(THU_MUC_DATA / "supermarket_sales_vn.csv")
        self.assertEqual(len(giao_dich), 1000)


class TestThongKe(unittest.TestCase):
    def test_tan_suat(self):
        self.assertEqual(tinh_tan_suat(1, 4), 25.0)
        self.assertEqual(tinh_tan_suat(0, 0), 0.0)

    def test_mode(self):
        self.assertEqual(tim_mode([1, 2, 2, 3, 3]), [2, 3])
        self.assertEqual(tim_mode([1, 2, 3]), [])
        self.assertEqual(tim_mode([]), [])
        self.assertEqual(dinh_dang_mode([]), "Không có mode")
        self.assertEqual(dinh_dang_mode([6.0]), "6")


if __name__ == "__main__":
    unittest.main()
