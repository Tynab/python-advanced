import unittest
from datetime import date
from decimal import Decimal

from bai_tap.bai2 import (
    BIEU_THUE_2026,
    HanhDong,
    NhanVien,
    chon_quy_dinh,
    la_so_nguyen_to,
    lam_tron_dong,
    tinh_bao_hiem,
    tinh_luong,
    tinh_thue_tncn,
    xac_dinh_hanh_dong,
)

D = Decimal


class TestHanhDong(unittest.TestCase):
    def test_tang_dung_7_phan_tram_thi_ban(self):
        self.assertEqual(xac_dinh_hanh_dong(10.0, 10.7), HanhDong.BAN)
        self.assertEqual(xac_dinh_hanh_dong(20.0, 21.4), HanhDong.BAN)
        self.assertEqual(xac_dinh_hanh_dong(3.0, 3.21), HanhDong.BAN)

    def test_giam_dung_5_phan_tram_thi_mua(self):
        self.assertEqual(xac_dinh_hanh_dong(10.0, 9.5), HanhDong.MUA)
        self.assertEqual(xac_dinh_hanh_dong(7.0, 6.65), HanhDong.MUA)

    def test_trong_khoang_thi_giu(self):
        self.assertEqual(xac_dinh_hanh_dong(10.0, 10.69), HanhDong.GIU)
        self.assertEqual(xac_dinh_hanh_dong(10.0, 9.51), HanhDong.GIU)
        self.assertEqual(xac_dinh_hanh_dong(10.0, 10.0), HanhDong.GIU)

    def test_gia_truoc_khong_hop_le(self):
        with self.assertRaises(ValueError):
            xac_dinh_hanh_dong(0, 1)


class TestSoNguyenTo(unittest.TestCase):
    def test_cac_truong_hop_bien(self):
        for so in (-7, 0, 1, 4, 9, 25, 82, 95):
            self.assertFalse(la_so_nguyen_to(so), so)
        for so in (2, 3, 5, 29, 97):
            self.assertTrue(la_so_nguyen_to(so), so)


class TestThueTNCN(unittest.TestCase):
    def test_khong_co_thu_nhap_tinh_thue(self):
        self.assertEqual(tinh_thue_tncn(D("0"), BIEU_THUE_2026), D("0"))
        self.assertEqual(tinh_thue_tncn(D("-5"), BIEU_THUE_2026), D("0"))

    def test_dung_moc_cac_bac(self):
        # Cộng dồn từng bậc: 10tr x 5%, 20tr x 10%, 30tr x 20%, 40tr x 30%.
        self.assertEqual(tinh_thue_tncn(D("10000000"), BIEU_THUE_2026), D("500000"))
        self.assertEqual(tinh_thue_tncn(D("30000000"), BIEU_THUE_2026), D("2500000"))
        self.assertEqual(tinh_thue_tncn(D("60000000"), BIEU_THUE_2026), D("8500000"))
        self.assertEqual(tinh_thue_tncn(D("100000000"), BIEU_THUE_2026), D("20500000"))

    def test_khop_cong_thuc_rut_gon(self):
        # Kiểm tra chéo với cách tính rút gọn: thu nhập x thuế suất - số giảm trừ nhanh.
        rut_gon = (
            (D("10000000"), D("0.05"), D("0")),
            (D("30000000"), D("0.10"), D("500000")),
            (D("60000000"), D("0.20"), D("3500000")),
            (D("100000000"), D("0.30"), D("9500000")),
            (None, D("0.35"), D("14500000")),
        )
        for thu_nhap in range(0, 150_000_001, 1_234_567):
            x = D(thu_nhap)
            for can_tren, thue_suat, giam_nhanh in rut_gon:
                if can_tren is None or x <= can_tren:
                    ky_vong = lam_tron_dong(max(x * thue_suat - giam_nhanh, D("0")))
                    break
            self.assertEqual(tinh_thue_tncn(x, BIEU_THUE_2026), ky_vong, thu_nhap)


class TestQuyDinh(unittest.TestCase):
    def test_chon_theo_ngay(self):
        self.assertEqual(chon_quy_dinh(date(2026, 3, 1)).luong_co_so, D("2340000"))
        self.assertEqual(chon_quy_dinh(date(2026, 7, 1)).luong_co_so, D("2530000"))
        self.assertEqual(chon_quy_dinh(date(2026, 12, 1)).giam_tru_ban_than, D("15500000"))

    def test_chua_co_quy_dinh(self):
        with self.assertRaises(ValueError):
            chon_quy_dinh(date(2025, 12, 31))


class TestLuong(unittest.TestCase):
    def setUp(self):
        self.quy_dinh = chon_quy_dinh(date(2026, 12, 1))

    def test_tran_bao_hiem(self):
        # Trần BHXH/BHYT: 20 x 2.530.000 = 50.600.000; trần BHTN: 20 x 5.310.000 = 106.200.000.
        ky_vong = lam_tron_dong(D("50600000") * D("0.095")) + lam_tron_dong(D("80000000") * D("0.01"))
        self.assertEqual(tinh_bao_hiem(D("80000000"), self.quy_dinh), ky_vong)

    def test_thu_nhap_duoi_muc_giam_tru_khong_chiu_thue(self):
        ket_qua = tinh_luong(NhanVien(D("15000000"), D("2000000")), self.quy_dinh)
        self.assertEqual(ket_qua.thue_tncn, D("0"))
        self.assertEqual(ket_qua.luong_thuc_nhan, D("17000000") - ket_qua.bao_hiem)

    def test_nguoi_phu_thuoc_giam_thue(self):
        khong = tinh_luong(NhanVien(D("40000000"), D("0")), self.quy_dinh)
        mot = tinh_luong(NhanVien(D("40000000"), D("0"), so_nguoi_phu_thuoc=1), self.quy_dinh)
        self.assertLess(mot.thue_tncn, khong.thue_tncn)

    def test_ket_qua_la_so_dong(self):
        ket_qua = tinh_luong(NhanVien(D("12345678"), D("987654")), self.quy_dinh)
        for so_tien in (ket_qua.bao_hiem, ket_qua.thue_tncn, ket_qua.luong_thuc_nhan):
            self.assertEqual(so_tien, so_tien.to_integral_value())


if __name__ == "__main__":
    unittest.main()
