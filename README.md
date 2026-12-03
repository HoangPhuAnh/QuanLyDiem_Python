# QuanLyDiem_Python

Ứng dụng quản lý điểm học tập viết bằng Python. Chương trình đọc danh sách sinh viên từ CSV, tính điểm trung bình, xếp loại, tìm sinh viên có điểm trung bình cao nhất và xuất báo cáo.

## Yêu cầu môi trường
- Ubuntu/Linux (có thể dùng máy ảo hoặc WSL2)
- Python 3
- Git (để quản lý mã nguồn)

## Cấu trúc dự án
```text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── result/
│   └── baocao.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Định dạng dữ liệu đầu vào
Tệp `data/sinhvien.csv` có các cột:
`ma_sv,ho_ten,diem_python,diem_cSDL`

Mỗi điểm nằm trong khoảng từ 0 đến 10. Ví dụ:
```csv
SV01,Nguyen An,8.0,7.5
```

## Cách chạy chương trình
Mở Terminal tại thư mục gốc dự án và chạy:
```bash
python3 src/main.py
```
Bảng điểm được hiển thị trên màn hình; báo cáo thống kê được lưu tại `result/baocao.txt`.

## Chạy kiểm thử
```bash
python3 -m unittest discover -s tests -v
```

## Chức năng
- Đọc dữ liệu bằng thư viện `csv`.
- Tính điểm trung bình: (Điểm Python + Điểm CSDL) / 2.
- Xếp loại: Giỏi (từ 8,0); Khá (từ 6,5 đến dưới 8,0); Trung bình (từ 5,0 đến dưới 6,5); Yếu (dưới 5,0).
- Thống kê sinh viên có điểm trung bình cao nhất.
- Kiểm tra lỗi thiếu tệp và điểm không hợp lệ.

## Thông tin tác giả
- Họ tên: [Điền họ tên]
- Mã sinh viên: [Điền mã sinh viên]
- Lớp: [Điền lớp]
