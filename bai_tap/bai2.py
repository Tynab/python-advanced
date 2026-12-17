"""Logic của Bài 2: mua/bán cổ phiếu, số nguyên tố và tính lương.

Mọi phép tính tiền và tỷ lệ dùng Decimal để tránh sai số của số thực (float).
"""

import math
import random
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from enum import Enum

# ---------------------------------------------------------------------------
# Bài 1 - Quyết định mua, bán hoặc giữ cổ phiếu
# ---------------------------------------------------------------------------

NGUONG_BAN = Decimal("1.07")  # giá tăng từ 7% trở lên so với ngày trước thì bán
NGUONG_MUA = Decimal("0.95")  # giá giảm từ 5% trở lên so với ngày trước thì mua


class HanhDong(Enum):
    """Các quyết định có thể đưa ra sau khi so sánh giá cổ phiếu."""

    MUA = "Mua"
    BAN = "Bán"
    GIU = "Giữ nguyên"


def _sang_decimal(gia_tri):
    """Đổi số sang Decimal qua chuỗi để 10.7 giữ đúng là 10.7."""
    return gia_tri if isinstance(gia_tri, Decimal) else Decimal(str(gia_tri))


def xac_dinh_hanh_dong(gia_truoc, gia_sau):
    """Trả về quyết định giao dịch dựa trên tỷ lệ biến động giá.

    So sánh bằng phép nhân với Decimal thay vì chia số thực, nên giá tăng đúng 7%
    (10.0 lên 10.7) hay giảm đúng 5% (7.0 xuống 6.65) được xử lý đúng ngưỡng.
    """
    truoc = _sang_decimal(gia_truoc)
    sau = _sang_decimal(gia_sau)
    if truoc <= 0:
        raise ValueError("Giá ngày trước phải lớn hơn 0.")
    if sau >= truoc * NGUONG_BAN:
        return HanhDong.BAN
    if sau <= truoc * NGUONG_MUA:
        return HanhDong.MUA
    return HanhDong.GIU


def ket_qua_bai_1(gia_theo_ngay):
    """Tạo phần văn bản kết quả cho chuỗi giá cổ phiếu."""
    cac_dong = ["BÀI 1"]
    for vi_tri in range(len(gia_theo_ngay) - 1):
        hanh_dong = xac_dinh_hanh_dong(gia_theo_ngay[vi_tri], gia_theo_ngay[vi_tri + 1])
        cac_dong.append(f"- Ngày {vi_tri + 2}: {hanh_dong.value}")
    return "\n".join(cac_dong)


# ---------------------------------------------------------------------------
# Bài 2 - Kiểm tra số nguyên tố
# ---------------------------------------------------------------------------


def la_so_nguyen_to(so):
    """Kiểm tra số nguyên tố bằng cách thử các ước đến căn bậc hai."""
    if so < 2:
        return False
    for uoc in range(2, math.isqrt(so) + 1):
        if so % uoc == 0:
            return False
    return True


def ket_qua_bai_2(so_luong, seed):
    """Sinh một danh sách số có thể tái lập và mô tả tính nguyên tố."""
    bo_sinh = random.Random(seed)
    cac_so = [bo_sinh.randint(1, 99) for _ in range(so_luong)]
    cac_dong = ["BÀI 2"]
    for so in cac_so:
        ket_luan = "là số nguyên tố" if la_so_nguyen_to(so) else "không là số nguyên tố"
        cac_dong.append(f"- {so}: {ket_luan}.")
    return "\n".join(cac_dong)


# ---------------------------------------------------------------------------
# Bài 3 - Bảo hiểm, thuế thu nhập cá nhân và lương thực nhận
# ---------------------------------------------------------------------------

TY_LE_BHXH = Decimal("0.08")
TY_LE_BHYT = Decimal("0.015")
TY_LE_BHTN = Decimal("0.01")
HE_SO_DONG_BAO_HIEM_TOI_DA = 20


@dataclass(frozen=True)
class BacThue:
    """Một bậc của biểu thuế lũy tiến từng phần (theo tháng)."""

    can_tren: Decimal | None  # None nghĩa là không giới hạn trên
    thue_suat: Decimal


@dataclass(frozen=True)
class QuyDinhLuong:
    """Các mức quy định áp dụng từ một ngày hiệu lực.

    Các mức này đổi gần như mỗi năm, nên luôn ghi kèm nguồn văn bản.
    """

    ngay_hieu_luc: date
    luong_co_so: Decimal
    luong_toi_thieu_vung: Decimal
    giam_tru_ban_than: Decimal
    giam_tru_nguoi_phu_thuoc: Decimal
    bieu_thue: tuple[BacThue, ...]
    nguon: str


# Biểu thuế 5 bậc theo Luật Thuế TNCN số 109/2025/QH15, áp dụng cho thu nhập
# từ tiền lương, tiền công từ kỳ tính thuế 2026.
BIEU_THUE_2026 = (
    BacThue(Decimal("10000000"), Decimal("0.05")),
    BacThue(Decimal("30000000"), Decimal("0.10")),
    BacThue(Decimal("60000000"), Decimal("0.20")),
    BacThue(Decimal("100000000"), Decimal("0.30")),
    BacThue(None, Decimal("0.35")),
)

_NGUON_2026 = (
    "Giảm trừ gia cảnh: Nghị quyết 110/2025/UBTVQH15 (từ kỳ tính thuế 2026); "
    "biểu thuế: Luật Thuế TNCN 109/2025/QH15; "
    "lương tối thiểu vùng I: Nghị định 293/2025/NĐ-CP (từ 01/01/2026)"
)

# Sắp xếp theo ngày hiệu lực tăng dần. Lương tối thiểu vùng dùng mức vùng I.
CAC_QUY_DINH = (
    QuyDinhLuong(
        ngay_hieu_luc=date(2026, 1, 1),
        luong_co_so=Decimal("2340000"),
        luong_toi_thieu_vung=Decimal("5310000"),
        giam_tru_ban_than=Decimal("15500000"),
        giam_tru_nguoi_phu_thuoc=Decimal("6200000"),
        bieu_thue=BIEU_THUE_2026,
        nguon=_NGUON_2026 + "; lương cơ sở: Nghị định 73/2024/NĐ-CP",
    ),
    QuyDinhLuong(
        ngay_hieu_luc=date(2026, 7, 1),
        luong_co_so=Decimal("2530000"),
        luong_toi_thieu_vung=Decimal("5310000"),
        giam_tru_ban_than=Decimal("15500000"),
        giam_tru_nguoi_phu_thuoc=Decimal("6200000"),
        bieu_thue=BIEU_THUE_2026,
        nguon=_NGUON_2026 + "; lương cơ sở: Nghị định 161/2026/NĐ-CP (từ 01/07/2026)",
    ),
)


def chon_quy_dinh(ngay_tinh_luong):
    """Chọn bộ quy định mới nhất đã có hiệu lực tại ngày tính lương."""
    hop_le = [qd for qd in CAC_QUY_DINH if qd.ngay_hieu_luc <= ngay_tinh_luong]
    if not hop_le:
        raise ValueError(f"Chưa có quy định cho ngày {ngay_tinh_luong:%d/%m/%Y}.")
    return hop_le[-1]


def lam_tron_dong(so_tien):
    """Làm tròn đến đồng, vì tiền đồng không có phần lẻ."""
    return _sang_decimal(so_tien).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class NhanVien:
    """Dữ liệu đầu vào để tính lương của một nhân viên.

    Giả định: bảo hiểm tính trên lương cơ bản, toàn bộ phụ cấp chịu thuế,
    nhân viên làm việc ở vùng I.
    """

    luong_co_ban: Decimal
    phu_cap: Decimal
    so_nguoi_phu_thuoc: int = 0


@dataclass(frozen=True)
class KetQuaLuong:
    """Các khoản đã làm tròn đến đồng."""

    bao_hiem: Decimal
    thue_tncn: Decimal
    luong_thuc_nhan: Decimal


def tinh_bao_hiem(luong_co_ban, quy_dinh):
    """Tính tổng BHXH, BHYT và BHTN người lao động phải đóng.

    BHXH và BHYT đóng tối đa trên 20 lần lương cơ sở; BHTN đóng tối đa trên
    20 lần lương tối thiểu vùng.
    """
    luong = _sang_decimal(luong_co_ban)
    tran_bhxh_bhyt = quy_dinh.luong_co_so * HE_SO_DONG_BAO_HIEM_TOI_DA
    tran_bhtn = quy_dinh.luong_toi_thieu_vung * HE_SO_DONG_BAO_HIEM_TOI_DA
    bhxh = lam_tron_dong(min(luong, tran_bhxh_bhyt) * TY_LE_BHXH)
    bhyt = lam_tron_dong(min(luong, tran_bhxh_bhyt) * TY_LE_BHYT)
    bhtn = lam_tron_dong(min(luong, tran_bhtn) * TY_LE_BHTN)
    return bhxh + bhyt + bhtn


def tinh_thue_tncn(thu_nhap_tinh_thue, bieu_thue):
    """Tính PIT theo biểu thuế lũy tiến từng phần (cộng thuế từng bậc)."""
    con_lai = _sang_decimal(thu_nhap_tinh_thue)
    if con_lai <= 0:
        return Decimal("0")
    thue = Decimal("0")
    can_duoi = Decimal("0")
    for bac in bieu_thue:
        can_tren = bac.can_tren
        phan_trong_bac = con_lai if can_tren is None else min(con_lai, can_tren - can_duoi)
        thue += phan_trong_bac * bac.thue_suat
        con_lai -= phan_trong_bac
        if con_lai <= 0:
            break
        can_duoi = can_tren
    return lam_tron_dong(thue)


def tinh_luong(nhan_vien, quy_dinh):
    """Trả về bảo hiểm, PIT và lương thực nhận của nhân viên."""
    bao_hiem = tinh_bao_hiem(nhan_vien.luong_co_ban, quy_dinh)
    tong_thu_nhap = nhan_vien.luong_co_ban + nhan_vien.phu_cap
    giam_tru = (
        quy_dinh.giam_tru_ban_than
        + quy_dinh.giam_tru_nguoi_phu_thuoc * nhan_vien.so_nguoi_phu_thuoc
    )
    thu_nhap_tinh_thue = max(tong_thu_nhap - bao_hiem - giam_tru, Decimal("0"))
    thue_tncn = tinh_thue_tncn(thu_nhap_tinh_thue, quy_dinh.bieu_thue)
    return KetQuaLuong(
        bao_hiem=bao_hiem,
        thue_tncn=thue_tncn,
        luong_thuc_nhan=tong_thu_nhap - bao_hiem - thue_tncn,
    )


def sinh_nhan_vien_mau(so_luong, seed):
    """Sinh dữ liệu nhân viên mẫu có thể tái lập, làm tròn đến đồng."""
    bo_sinh = random.Random(seed)
    return [
        NhanVien(
            luong_co_ban=lam_tron_dong(bo_sinh.uniform(5_000_000, 100_000_000)),
            phu_cap=lam_tron_dong(bo_sinh.uniform(0, 10_000_000)),
        )
        for _ in range(so_luong)
    ]


def ket_qua_bai_3(nhan_vien_mau, quy_dinh):
    """Định dạng kết quả tính lương của danh sách nhân viên."""
    cac_dong = ["BÀI 3", f"(Quy định áp dụng từ {quy_dinh.ngay_hieu_luc:%d/%m/%Y})"]
    for vi_tri, nhan_vien in enumerate(nhan_vien_mau, start=1):
        ket_qua = tinh_luong(nhan_vien, quy_dinh)
        cac_dong.extend(
            [
                f"- Nhân viên {vi_tri}:",
                f"    + Lương cơ bản: {nhan_vien.luong_co_ban:,.0f}",
                f"    + Phụ cấp: {nhan_vien.phu_cap:,.0f}",
                f"    + Bảo hiểm (BH): {ket_qua.bao_hiem:,.0f}",
                f"    + Thuế TNCN (PIT): {ket_qua.thue_tncn:,.0f}",
                f"    + Lương thực nhận: {ket_qua.luong_thuc_nhan:,.0f}",
            ]
        )
    return "\n".join(cac_dong)
