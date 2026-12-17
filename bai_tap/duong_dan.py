"""Xác định thư mục gốc của repo để notebook chạy đúng ở bất kỳ thư mục nào."""

from pathlib import Path

DAU_HIEU_THU_MUC_GOC = "requirements.in"


def tim_thu_muc_goc(bat_dau=None):
    """Đi ngược từ thư mục bắt đầu lên trên cho tới khi gặp file đánh dấu gốc repo."""
    bat_dau = Path(bat_dau or Path.cwd()).resolve()
    for thu_muc in (bat_dau, *bat_dau.parents):
        if (thu_muc / DAU_HIEU_THU_MUC_GOC).is_file():
            return thu_muc
    raise FileNotFoundError(
        f"Không tìm thấy thư mục gốc repo (chứa {DAU_HIEU_THU_MUC_GOC}) từ {bat_dau}."
    )


THU_MUC_GOC = tim_thu_muc_goc(Path(__file__).parent)
THU_MUC_DATA = THU_MUC_GOC / "data"
THU_MUC_OUTPUT = THU_MUC_GOC / "output"
