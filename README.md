# BÀI TẬP
1. Vui chơi với list. Viết mã để thực hiện:
    1. Chỉ lấy các phần tử ở vị trí chẵn trong chuỗi (0, 2, 4, 6, …, 20).
    2. Chỉ lấy các phần tử ở vị trí lẻ trong chuỗi (1, 3, 5, …, 19).
2. Thực hiện lại các bài tập trong bài trước và lưu kết quả vào file text.
3. Đọc file “supermarket_sales_vn.csv” và tính:
    1. Tần số & tần suất khách hàng mua ở TP HCM, Hà Nội, Đà Nẵng.
    2. Tần số & tần suất khách hàng Nam, Nữ.
    3. Mean, median, mod của Total và Rating.

# CÀI ĐẶT VÀ CHẠY
1. Cài Python 3.11, bản 3.11.5 trở lên (xem `.python-version`).
2. Cài thư viện: `pip install -r requirements.txt`
3. Mở notebook: `jupyter lab` rồi chọn `DA08_BaiTap1_An.ipynb`, `DA08_BaiTap2_An.ipynb` hoặc `DA08_BaiTap3_An.ipynb`.
4. Chạy test: `python -m unittest discover -s tests -t .`

# CẤU TRÚC THƯ MỤC
- `bai_tap/`: các hàm của Bài 2 và Bài 3, được notebook import và được kiểm thử.
- `tests/`: unit test.
- `data/`: dữ liệu đầu vào (`supermarket_sales_vn.csv`).
- `output/`: kết quả Bài 2 ghi ra (`DA08_BaiTap2_An.txt`).
- `requirements.in`: các thư viện cấp cao; `requirements.txt` ghim mọi phiên bản, sinh lại bằng `pip-compile requirements.in --output-file requirements.txt`.

# QUY ĐỊNH DÙNG CHO BÀI 2
Bài 2 tính lương theo quy định có hiệu lực tại ngày tính lương (mặc định 01/12/2026):
- Giảm trừ bản thân 15,5 triệu, người phụ thuộc 6,2 triệu/tháng: Nghị quyết 110/2025/UBTVQH15, từ kỳ tính thuế 2026.
- Biểu thuế lũy tiến 5 bậc: Luật Thuế thu nhập cá nhân số 109/2025/QH15, từ kỳ tính thuế 2026.
- Lương tối thiểu vùng I 5.310.000 đồng: Nghị định 293/2025/NĐ-CP, từ 01/01/2026.
- Lương cơ sở 2.340.000 đồng (Nghị định 73/2024/NĐ-CP), lên 2.530.000 đồng từ 01/07/2026 (Nghị định 161/2026/NĐ-CP).

Khi quy định thay đổi, thêm một mục mới vào `CAC_QUY_DINH` trong `bai_tap/bai2.py`.
