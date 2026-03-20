# Master Data 🗄️

Đây là khu vực "Nhà Kho" chứa toàn bộ Dữ Liệu Gốc. Hãy import (nhập) 5 file CSV vào trong trang này để Notion tạo thành 5 bảng Database riêng biệt.

*(Lưu ý: Không thao tác công việc hàng ngày ở đây).*

---

[1. Khóa Học](Khoa_Hoc.csv)

[2. Đợt Tuyển Sinh](Dot_Tuyen_Sinh.csv)

[3. Học Viên](Hoc_Vien.csv)

[4. Đăng Ký Học](Dang_Ky_Hoc.csv)

[5. Nhật Ký Chăm Sóc](Nhat_Ky_Cham_Soc.csv)

---
> **⚡ LƯU Ý QUAN TRỌNG SAU KHI IMPORT:**
> Do giới hạn của file CSV, Notion sẽ nhận diện tất cả các cột chứa chữ "(Relation)", "(Formula)", "(Rollup)" thành định dạng Text thông thường. 
> 
> **Nhờ bạn chuyển Type (Định dạng) của các cột về đúng loại:**
> 1. **Khóa Học (Course):** 
>    * Chuyển "Tổng số Đăng Ký (Rollup)" thành kiểu `Rollup`. Trỏ tới Relation `Đợt Tuyển Sinh`, chọn Property `Đăng Ký Học`, tính `Count all`.
> 2. **Đợt Tuyển Sinh (Batch):** 
>    * Chuyển "Khóa Học (Relation)" thành kiểu `Relation` trỏ tới bảng `Khóa Học`.
>    * Ở bảng này, bạn cần tạo thêm 1 cột `Relation` trỏ tới bảng `Đăng Ký Học` để kết nối học viên.
> 3. **Đăng Ký Học (Registration):** 
>    * Chuyển "Lớp Học (Relation)" thành kiểu `Relation` trỏ tới bảng `Đợt Tuyển Sinh`.
