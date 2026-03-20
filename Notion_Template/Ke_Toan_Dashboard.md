# Kế Toán Dashboard 💰

*Khu vực dành riêng cho đối chiếu thu dọn công nợ Học phí, Trả góp.*

---
>(Gợi ý setup: Gõ lệnh `/linked view of database` và kéo các bảng từ Master Data ra đây)

### 🔴 Danh sách Con Nợ / Đang Trả Góp
- Tạo Linked View của bảng: **Đăng Ký Học**
- Chọn Filter (Bộ Lọc): `Tình trạng thanh toán` = `Đang trả góp`
-> Hiển thị rõ Cột thông tin: Học viên, Lớp học, Ngày Kích hoạt, Phí đóng thêm.

### 🟣 Các trường hợp Bảo Lưu Đổi Khóa (Có chênh lệch phí)
- Tạo Linked View của bảng: **Đăng Ký Học**
- Chọn Filter (Bộ Lọc): `Trạng thái học tập` = `Bảo Lưu` HOẶC Cột `Phí đóng thêm` > `0`
