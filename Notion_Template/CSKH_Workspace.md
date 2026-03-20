# CSKH Workspace 👩‍💻

*(Trạm làm việc cá nhân của đội ngũ chăm sóc. Chỉ hiển thị Khách hàng và Việc của chính bạn).*

---
>(Gợi ý setup: Gõ lệnh `/linked view of database` và kéo các bảng từ Master Data ra đây)

### 🚨 Việc Hôm Nay
- Kéo bảng: **Nhật Ký Chăm Sóc**
- Lọc 1: `Người Thực Hiện` = `Me`
- Lọc 2: `Hẹn Ngày Nhắc Lại` is on or before `Today`
- Lọc 3: `Trạng Thái Việc` (Chưa tick hoàn thành)

### 👥 Khách Của Tôi
- Kéo bảng: **Học Viên**
- Lọc: `Người Phụ Trách` (trong bảng Đăng Ký Học) = `Me`

### ⚠️ Sắp Hết Hạn / Đến Hạn Upsell
- Kéo bảng: **Đăng Ký Học**
- Lọc: `Người Phụ Trách` = `Me`
- Lọc tiếp: Cột `Cảnh Báo Hạn` có chứa chữ `Sắp Hết Hạn` (Để giục hoặc cắt thẻ học viện)
