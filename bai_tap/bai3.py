"""Logic của Bài 3: đọc dữ liệu bán hàng và tính thống kê."""

import csv
from collections import Counter
from dataclasses import dataclass

DAU_FILE_CON_TRO_LFS = "version https://git-lfs"


@dataclass(frozen=True)
class GiaoDich:
    """Các trường của một giao dịch cần dùng cho ba yêu cầu thống kê."""

    thanh_pho: str
    gioi_tinh: str
    tong_tien: float
    danh_gia: float


def doc_giao_dich(duong_dan):
    """Đọc CSV theo tên cột và chuyển các giá trị số sang float."""
    with duong_dan.open("r", encoding="utf-8-sig", newline="") as tep:
        dong_dau = tep.readline()
        if dong_dau.startswith(DAU_FILE_CON_TRO_LFS):
            raise ValueError(
                f"{duong_dan} chỉ là file con trỏ Git LFS, không phải dữ liệu thật. "
                "Hãy chạy `git lfs pull` hoặc tải lại repo."
            )
        tep.seek(0)
        giao_dich = [
            GiaoDich(
                thanh_pho=dong["City"],
                gioi_tinh=dong["Gender"],
                tong_tien=float(dong["Total"]),
                danh_gia=float(dong["Rating"]),
            )
            for dong in csv.DictReader(tep)
        ]
    if not giao_dich:
        raise ValueError("File dữ liệu không có giao dịch nào.")
    return giao_dich


def tinh_tan_suat(tan_so, tong_so):
    """Đổi tần số sang phần trăm; trả về 0 nếu tổng mẫu bằng 0."""
    return tan_so * 100 / tong_so if tong_so else 0.0


def tim_mode(cac_gia_tri):
    """Trả về toàn bộ mode; trả danh sách rỗng nếu mọi giá trị chỉ xuất hiện một lần."""
    tan_so = Counter(cac_gia_tri)
    if not tan_so:
        return []
    so_lan_lon_nhat = max(tan_so.values())
    if so_lan_lon_nhat == 1:
        return []
    return sorted(gia_tri for gia_tri, so_lan in tan_so.items() if so_lan == so_lan_lon_nhat)


def dinh_dang_mode(cac_mode):
    """Định dạng một hoặc nhiều mode để hiển thị trong báo cáo."""
    if not cac_mode:
        return "Không có mode"
    return ", ".join(f"{gia_tri:g}" for gia_tri in cac_mode)
