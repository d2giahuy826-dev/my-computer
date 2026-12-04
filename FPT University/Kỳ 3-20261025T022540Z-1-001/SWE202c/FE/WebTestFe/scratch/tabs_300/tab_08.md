# 8. Cấu hình, Version control, CI/CD & Triển khai (Cutover, Blue-Green)

## 8.1 Quản lý cấu hình, Version control & CI/CD

| Công cụ / Thực hành | Trọng tâm chính | Câu hỏi liên quan |
| :--- | :--- | :--- |
| **Configuration management** | Đảm bảo **tính nhất quán giữa các môi trường** & hiệu năng/chức năng sản phẩm | SU26-RE Q5 (**A**), SP26-FE Q24 (**A**) |
| **Version control (Git)** | Quản lý lịch sử thay đổi mã nguồn. Thực hành khuyến nghị: **Frequent commits with clear messages; Branching for features; Regular code reviews** | SU26-RE Q15 (**A**), SP26-FE Q44 (**A, C, D**) |
| **Change management vs Version control** | Change mgmt tập trung vào **quy trình** (chuyển đổi mượt mà); Version control tập trung vào **lịch sử code** | SU26-FE Q26 (**A**), SP26-RE Q39 (**A**), Q41 (**A**) |
| **Continuous Integration (CI)** | Là một phần (subset) của Continuous Delivery pipeline; **cảnh báo developer khi build/test lỗi nhưng KHÔNG tự xóa code đã commit** | SWE201c-RE Q21 (**B** — chọn câu sai) |

## 8.2 Chiến lược Triển khai (Deployment & Cutover — SWE201c)

- **Yếu tố then chốt khi lập kế hoạch Deployment** (SWE201c-FE Q1 — **C**): **các bước đã được lên kế hoạch cho việc cài đặt** (*The planned steps for installation*).
- **Blue-Green Deployment** (SWE201c-RE Q30 — **A**): chuyển đổi qua lại giữa **hai môi trường** (Blue và Green) để giảm thời gian chết (*reduce downtime*).
- **So sánh các chiến lược Cutover (Chuyển đổi hệ thống):**
  - **Cold backup:** máy thay thế mới ở trạng thái **sẵn sàng để cài đặt và thiết lập toàn bộ** (*ready for a full setup and install*) (SWE201c-RE Q1 — **C**).
  - **Warm standby:** máy thay thế **đang chạy sẵn và sẵn sàng cho việc cài đặt** (*running and ready for installation*) (SWE201c-FE Q25 — **B**).

> **Mẹo nhớ nhanh phân biệt Cutover:**
> - *"ready for a **full setup and install**"* (chưa chạy sẵn, phải setup từ đầu) → **Cold backup (C)**.
> - *"machine **running** and ready for installation"* (đang chạy sẵn) → **Warm standby (B)**.
> - *"switching between **two environments**"* → **Blue-Green Deployment (A)**.
