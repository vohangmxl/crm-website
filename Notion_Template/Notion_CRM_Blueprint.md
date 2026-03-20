# BẢN ĐỒ QUY HOẠCH CRM TỔNG THỂ (NOTION CRM BLUEPRINT)

Đây là tài liệu chủ chốt (Master Plan), cung cấp cái nhìn từ **Mô hình tổng quan nhất (Architecture)** đến **Thực thi chi tiết nhất (Setup & Operation)** của toàn bộ hệ thống Notion CRM.

---

## PHẦN 1: TƯ DUY KIẾN TRÚC & GIẢI PHÁP TỔNG THỂ (MACRO VIEW)

Hệ thống được thiết kế theo dạng **Cơ sở dữ liệu quan hệ (Relational Database)** thay cho phương pháp quản lý "phẳng" (Flat data / Excel) với nguyên lý cốt lõi: **"Trái tim và Mạch máu"**.

### 👉 Giải Pháp Cho Vấn Đề Hiện Tại
- Không còn việc mỗi khóa học là một danh sách rời rạc.
- Có góc nhìn 360 độ (360-degree View) về một Học viên: Xem được toàn bộ lịch sử học tập, số tiền đã đóng, lịch sử chăm sóc và yêu cầu bảo lưu/chuyển đổi.
- Hệ thống nhắc lịch tự động: Máy giao việc cho người, thay vì con người phải cố nhớ.

### 👉 Cấu trúc 5 Bảng Cốt Lõi (5 Core Databases)
Hệ thống xoay quanh 5 bảng dữ liệu được liên kết chặt chẽ:
1. **🫀 BẢNG HỌC VIÊN (Contacts - Trái tim của hệ thống):** Mỗi khách hàng CHỈ XUẤT HIỆN 1 LẦN. Lưu trữ các hồ sơ chất lượng như kỳ vọng đầu vào/đầu ra, lịch sử quá trình.
2. **📚 BẢNG KHÓA HỌC (Products):** Danh mục sản phẩm công ty cung cấp (Tư duy, Tiếng Anh,...).
3. **🗓️ BẢNG ĐỢT TUYỂN SINH (Batches):** Các đợt mở lớp cụ thể của từng khóa học.
4. **🔗 BẢNG ĐĂNG KÝ HỌC (Enrollments):** Sinh ra khi có một giao dịch kích hoạt khóa học. Quản lý hạn thẻ, trả góp, bảo lưu.
5. **⏰ BẢNG NHẬT KÝ CHĂM SÓC (Tasks):** Nơi CSKH ghi log nhắc việc, lưu ghi chú tư vấn, hệ thống gửi thông báo gia hạn/upsell.

---

## PHẦN 2: CẨM NANG THIẾT LẬP CHI TIẾT (MICRO VIEW)

Đây là kim chỉ nam để bạn tạo các cột (Properties) và liên kết (Relations) trên Notion. 5 Database này được giấu trong **[Master Data]**.

### 1. Bảng 📚 KHÓA HỌC
- **Tên Khóa Học** | Định dạng: `Title (Aa)` | VD: Tư duy, Tiếng Anh Giao Tiếp
- **Nhóm Khóa Học** | Định dạng: `Select` | VD: Kỹ năng mềm, Ngôn ngữ
- **Giá Niêm Yết** | Định dạng: `Number` | VD: 2,000,000
- **Tổng số Đăng Ký** | Định dạng: **`Rollup`** | Lấy từ `Đợt Tuyển Sinh` -> `Đăng Ký Học` -> Chọn `Count all`.

### 2. Bảng 🗓️ ĐỢT TUYỂN SINH
- **Tên Đợt / Lớp** | Định dạng: `Title (Aa)` | VD: Tư Duy K11
- **Thuộc về Khóa Học** | Định dạng: **`Relation`** | Trỏ tới: **Bảng KHÓA HỌC**
- **Tình Trạng** | Định dạng: `Status` | `Sắp mở`, `Đang diễn ra`, `Đã kết thúc`
- **Ngày Khai Giảng** | Định dạng: `Date` 

### 3. Bảng 🫀 HỌC VIÊN
*(Mỗi người chỉ có 1 dòng duy nhất)*
- **Họ và Tên** | Định dạng: `Title (Aa)`
- **SĐT** | Định dạng: `Phone`
- **Email** | Định dạng: `Email`
- **Nguồn** | Định dạng: `Select` | VD: Zalo, Form FB
- **Mục Tiêu Kì Vọng** | Định dạng: `Text` | Ghi chú lý do họ đi học
- **Trạng Thái Phễu** | Định dạng: `Status` | `Tiềm năng`, `Đang học`, `Đã tốt nghiệp`, `VIP`
- **Lịch sử học tập** | Định dạng: **`Rollup`** | Kéo từ bảng Đăng Ký Học.

### 4. Bảng 🔗 ĐĂNG KÝ HỌC (Bảng Quan Trọng Nhất)
*(1 dòng = 1 lượt mua/kích hoạt)*
- **Mã Đăng Ký** | Định dạng: `Title (Aa)` | VD: Nguyễn Văn A - K11 Tư Duy
- **Học Viên** | Định dạng: **`Relation`** | Trỏ tới: **Bảng HỌC VIÊN**
- **Lớp Học** | Định dạng: **`Relation`** | Trỏ tới: **Bảng ĐỢT TUYỂN SINH**
- **Người Phụ Trách**| Định dạng: `Person` | Tên nhân viên CSKH
- **Tình trạng Học** | Định dạng: `Status` | `Đang học`, `Tốt nghiệp`, `Bảo lưu`, `Đổi khóa`
- **Tình trạng Phí** | Định dạng: `Status` | `Hoàn thành`, `Đang trả góp`
- **Link tới lớp cũ** | Định dạng: **`Relation`** | Trỏ ngược lại chính Bảng ĐĂNG KÝ HỌC (cho việc Đổi khóa)
- **Cột Tính Ngày (Thời gian):**
  - **Ngày kích hoạt** | `Date` (Ngày cấp quyền)
  - **Số ngày gốc** | `Number` (VD: 90 ngày)
  - **Số ngày gia hạn** | `Number` (VD: 15)
  - **Ngày hết hạn thực tế** | **`Formula`** | `dateAdd(prop("Ngày kích hoạt"), prop("Số ngày gốc") + prop("Số ngày gia hạn"), "days")`
  - **Đếm ngược / Trạng thái**| **`Formula`** | Dùng `dateBetween` trả về: `"🔴 Sắp Hết Hạn"`, `"⚫ Khóa Thẻ"`, `"🟢 Đang Học"`.

### 5. Bảng ⏰ NHẬT KÝ CHĂM SÓC
- **Nội dung** | Định dạng: `Title (Aa)`
- **Thuộc Học Viên** | Định dạng: **`Relation`** | Trỏ tới: **Bảng HỌC VIÊN**
- **Thuộc Khóa Học** | Định dạng: **`Relation`** | Trỏ tới: **Bảng ĐĂNG KÝ HỌC**
- **Phân loại Task** | Định dạng: `Select` | `Hỗ trợ`, `Đòi nợ`, `Xin Gia Hạn`, `Upsell`
- **Người Thực Hiện** | Định dạng: `Person`
- **Hẹn Ngày Nhắc Lại**| Định dạng: `Date` | Phục vụ tự động nhắc việc cho CSKH
- **Đã Xong** | Định dạng: `Checkbox`

---

## PHẦN 3: LĂNG KÍNH HOẠT ĐỘNG (ROLE-BASED VIEWS)

Từ 5 bảng gốc trên, hệ thống chia ra 3 Giao diện làm việc (Dashboards) tương ứng với 3 Vai trò:

### 👑 1. Admin Dashboard (Trưởng nhóm: Chị Thảo)
- **Phân bổ Lead:** Xem danh sách khách đăng ký mới (Chưa có Assignee) để chỉ định nhân viên CSKH.
- **Duyệt Gia hạn:** Xem danh sách Yêu cầu gia hạn, quyết định cấp thêm ngày (VD: nhập 15 ngày vào bảng Đăng ký học) và đóng tick hoàn thành.
- **Theo dõi KPIs:** Nắm bắt tổng quan tiến độ của đội ngũ.

### 👩‍💻 2. CSKH Workspace (Nhân viên CSKH)
- **Bộ lọc động (Me Filter):** Chỉ nhìn thấy khách hàng do chính mình phụ trách.
- **Việc Hôm Nay (Today Tasks):** Danh sách các lịch hẹn, cuộc gọi cần thực hiện trong ngày.
- **Cảnh báo thẻ:** Danh sách Học viên sắp hết hạn cần ngắt quyền truy cập web.
- **Cơ hội Upsell:** Tự động lọc ra những học viên đã tốt nghiệp trên 3 tháng để chào bán khóa học nâng cao.

### 💰 3. Kế Toán Dashboard (Accounting)
- Chỉ tập trung vào View hiển thị **Công nợ / Trả góp** để đòi tiền.
- Quản lý các case phát sinh bù trừ chênh lệch (Bảo lưu, đổi khóa).

---

## PHẦN 4: THIẾT LẬP DATABASE TEMPLATE ƯU VIỆT

Giúp mở màn hình của 1 Khóa học ra là thấy tự động hiển thị học viên của môn đó:
1. Vào `KHÓA HỌC` -> `New template` -> Đặt tên: "Chi tiết Khóa Học".
2. Dùng lệnh `/linked view of database` kéo bảng `ĐĂNG KÝ HỌC` ra.
3. Chỉnh `Filter` cho cột `Khóa học` = **"Chi tiết Khóa Học"** (Tên template).
4. Lưu lại làm mặc định. Từ nay tạo khóa học mới, hệ thống sẽ tự động lọc danh sách thành viên cho khóa học đó.
