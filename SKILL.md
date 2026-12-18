---
name: vn-the-thuc-van-ban-nd30-audit
description: >-
  Kích hoạt khi: Cần rà soát toàn diện file Word/PDF văn bản hành chính, công văn, quyết định, tờ trình trước khi trình ký ban hành hoặc nộp cơ quan nhà nước. Kiểm soát 100% thông số khổ giấy A4 (210 x 297 mm), định lề (trên/dưới 20-25 mm, trái 30-35 mm, phải 15-20 mm), phông Times New Roman Unicode TCVN 6909:2001 cỡ 13-14 chữ đen, đánh số trang Ả Rập canh giữa lề trên ẩn trang 1 và 9 thành phần thể thức Phụ lục I Nghị định 30/2020/NĐ-CP. Đầu ra: Văn bản đạt chuẩn 100% thông số A4, lề, phông Times New Roman 13-14 và số trang ẩn trang 1.
---

# Kiểm tra và Chuẩn hóa Kỹ thuật Trình bày Văn bản Hành chính theo Nghị định 30/2020/NĐ-CP

> **Nhóm chuyên môn:** Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính | **Repository:** `vbc-official/vn-the-thuc-van-ban-nd30-audit`

## 1. Khi nào kích hoạt
- Cần rà soát toàn diện file Word/PDF văn bản hành chính, công văn, quyết định, tờ trình trước khi trình ký ban hành hoặc nộp cơ quan nhà nước.
- Muốn chuyển đổi văn bản doanh nghiệp từ định dạng tự do sang chuẩn thể thức hành chính Nhà nước.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Nghị định số 30/2020/NĐ-CP ngày 05/03/2020 của Chính phủ về công tác văn thư (Phụ lục I: Thể thức và kỹ thuật trình bày văn bản hành chính).
- Tiêu chuẩn quốc gia TCVN 6909:2001 về bộ mã ký tự tiếng Việt Unicode.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại văn bản** | Công văn, Quyết định, Tờ trình, Báo cáo, Thông báo, Biên bản hoặc Quy chế. |
| **Cơ quan/Tổ chức ban hành** | Tên cơ quan chủ quản (nếu có) và tên đầy đủ của cơ quan/doanh nghiệp ban hành. |
| **Nội dung dự thảo** | Toàn văn nội dung dự thảo, danh sách căn cứ pháp lý, bảng biểu (nếu có) và nơi nhận. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Chuẩn hóa khổ giấy, định hướng và lề trang A4
  - Thiết lập khổ giấy A4 (210 mm x 297 mm) trình bày theo chiều dài (portrait); chỉ xoay ngang (297 mm x 210 mm) đối với bảng biểu rộng không tách phụ lục riêng.
  - Cài đặt lề trang: lề trên 20-25 mm, lề dưới 20-25 mm, lề trái 30-35 mm, lề phải 15-20 mm.

### Bước 2: Thiết lập phông chữ, bảng mã và kỹ thuật đánh số trang
  - Áp dụng phông chữ Times New Roman, bảng mã Unicode (TCVN 6909:2001), màu chữ đen tuyệt đối.
  - Nội dung chính dùng cỡ chữ 13 hoặc 14, kiểu chữ đứng; lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; giãn đoạn tối thiểu 6 pt.
  - Đánh số trang bằng chữ số Ả Rập (2, 3, 4...), cỡ 13-14, kiểu đứng, canh giữa lề trên và ẩn số trang 1.

### Bước 3: Kiểm tra 9 thành phần thể thức Phụ lục I Nghị định 30/2020/NĐ-CP
  - Kiểm tra Quốc hiệu (12-13 pt in hoa đậm) và Tiêu ngữ (13-14 pt đậm) kèm đường kẻ ngang nét liền bằng độ dài dòng chữ.
  - Kiểm tra Tên cơ quan ban hành (12-13 pt in hoa đậm, đường kẻ ngang dưới dài 1/3 đến 1/2), Số/ký hiệu (13 pt đứng), Địa danh và ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0 phía trước).
  - Kiểm tra phần Ký ban hành, Chức vụ người ký, Nơi nhận (11 pt đứng, kết thúc bằng dấu ./.) và xuất bản in PDF kiểm tra tràn trang.

## 5. Công thức & Quy tắc kiểm soát
- Lề trang chuẩn: Trên 20-25 mm | Dưới 20-25 mm | Trái 30-35 mm | Phải 15-20 mm.
- Số trang: chữ số Ả Rập, cỡ 13-14, đứng, canh giữa lề trên, ẩn số trang 1 (Different First Page).
- Ngày tháng năm: ngày 01-09 và tháng 01, 02 bắt buộc viết 2 chữ số (ví dụ: ngày 05 tháng 02 năm 2026).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Quên ẩn số trang 1 hoặc đặt số trang ở lề dưới thay vì canh giữa lề trên.
- [!] Dùng phông Arial/Calibri/VNI-Times hoặc gõ sai cỡ chữ trích yếu Công văn (12-13 pt đứng).
- [!] Đánh số chữ ký hoặc để chữ ký mồ côi đứng một mình sang trang mới.

### Checklist đầu ra bắt buộc
- [ ] Văn bản đạt chuẩn 100% thông số A4, lề, phông Times New Roman 13-14 và số trang ẩn trang 1
- [ ] Đầy đủ Quốc hiệu, Tiêu ngữ, Số/ký hiệu, Địa danh ngày tháng, Trích yếu, Nơi nhận kết thúc ./.
