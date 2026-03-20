# Admin Dashboard 👑

*Nơi tóm gọn toàn bộ phễu dữ liệu. Dùng để Phân bổ Data, Duyệt Gia hạn, và Theo dõi hiệu suất toàn hệ thống.*

---
>(Gợi ý setup: Gõ lệnh `/linked view of database` và chọn các bảng từ Master Data ra đây)

### 📥 Tab 1: Leads/Học viên chờ Phân bổ
- Tạo Linked View của bảng: **Đăng Ký Học**
- Chọn Filter (Bộ Lọc): `Người Phụ Trách` = `Empty`

### 🔔 Tab 2: Yêu cầu chờ Duyệt
- Tạo Linked View của bảng: **Nhật Ký Chăm Sóc**
- Chọn Filter: `Phân Loại Việc` = `Xin Gia Hạn thẻ`
- Chọn Filter tiếp: `Trạng Thái Việc` (Chưa tick)

### 📊 Tab 3: Tổng Phụ Trách
- Tạo Kanban Board View của bảng: **Học viên** hoặc **Đăng Ký Học** nhóm theo `Người Phụ Trách`.
