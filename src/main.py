"""Ứng dụng quản lý điểm học tập của sinh viên."""
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = PROJECT_ROOT / "data" / "sinhvien.csv"
DEFAULT_REPORT = PROJECT_ROOT / "result" / "baocao.txt"


def doc_du_lieu(duong_dan=DEFAULT_DATA):
    """Đọc dữ liệu CSV; kiểm tra trường và điểm hợp lệ."""
    sinh_vien = []
    try:
        with open(duong_dan, mode="r", encoding="utf-8-sig", newline="") as tep:
            reader = csv.DictReader(tep)
            required = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}
            if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
                raise ValueError("Tệp CSV thiếu cột dữ liệu bắt buộc.")
            for so_dong, dong in enumerate(reader, start=2):
                try:
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_cSDL"])
                except (TypeError, ValueError):
                    raise ValueError(f"Điểm không hợp lệ tại dòng {so_dong}.")
                if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                    raise ValueError(f"Điểm phải nằm trong khoảng 0 đến 10 (dòng {so_dong}).")
                if not dong["ma_sv"] or not dong["ho_ten"]:
                    raise ValueError(f"Thiếu mã sinh viên hoặc họ tên tại dòng {so_dong}.")
                sinh_vien.append({
                    "ma_sv": dong["ma_sv"].strip(),
                    "ho_ten": dong["ho_ten"].strip(),
                    "diem_python": diem_python,
                    "diem_cSDL": diem_csdl,
                })
    except FileNotFoundError:
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {duong_dan}")
    return sinh_vien


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Tính điểm trung bình của hai môn."""
    return (float(diem_python) + float(diem_csdl)) / 2


def xep_loai(diem_trung_binh):
    """Xếp loại học lực theo ngưỡng điểm của đề bài."""
    diem = float(diem_trung_binh)
    if diem >= 8.0:
        return "Giỏi"
    if diem >= 6.5:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    return "Yếu"


def tao_bao_cao(sinh_vien):
    """Tạo nội dung báo cáo thống kê."""
    if not sinh_vien:
        return "Tổng số sinh viên: 0\nKhông có dữ liệu để thống kê.\n"
    danh_sach = []
    for sv in sinh_vien:
        tb = tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        danh_sach.append((tb, sv))
    diem_cao_nhat = max(item[0] for item in danh_sach)
    top = [sv for tb, sv in danh_sach if tb == diem_cao_nhat]
    ten_top = ", ".join(f'{sv["ma_sv"]} - {sv["ho_ten"]}' for sv in top)
    return (
        f"Tổng số sinh viên: {len(sinh_vien)}\n"
        f"Điểm trung bình cao nhất: {diem_cao_nhat:.2f}\n"
        f"Sinh viên đạt kết quả cao nhất: {ten_top}\n"
    )


def hien_thi(sinh_vien):
    """In bảng điểm sinh viên ra màn hình."""
    print(f'{"Mã SV":<10} {"Họ tên":<20} {"Python":>8} {"CSDL":>8} {"Trung bình":>12} {"Xếp loại":>14}')
    print("-" * 78)
    for sv in sinh_vien:
        tb = tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        print(f'{sv["ma_sv"]:<10} {sv["ho_ten"]:<20} {sv["diem_python"]:>8.2f} '
              f'{sv["diem_cSDL"]:>8.2f} {tb:>12.2f} {xep_loai(tb):>14}')


def main():
    try:
        sinh_vien = doc_du_lieu()
        if not sinh_vien:
            print("Tệp dữ liệu chưa có sinh viên.")
            return
        hien_thi(sinh_vien)
        bao_cao = tao_bao_cao(sinh_vien)
        DEFAULT_REPORT.parent.mkdir(parents=True, exist_ok=True)
        DEFAULT_REPORT.write_text(bao_cao, encoding="utf-8")
        print("\n--- BÁO CÁO ---")
        print(bao_cao)
        print(f"Đã lưu báo cáo tại: {DEFAULT_REPORT.relative_to(PROJECT_ROOT)}")
    except (FileNotFoundError, ValueError) as loi:
        print(f"Lỗi: {loi}")


if __name__ == "__main__":
    main()
