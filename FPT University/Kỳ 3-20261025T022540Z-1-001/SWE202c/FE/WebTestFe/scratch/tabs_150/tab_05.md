# 5. Nguyên lý thiết kế OO, Control/God Class & Design Patterns

## 5.1 Nguyên lý thiết kế lớp, Modularity & Cohesion

- **Nguyên lý khi thiết kế lớp (ví dụ Movie shop)** (Slide 59):
  - **Encapsulation** (Đóng gói — A)
  - **Single Responsibility Principle (SRP)** (Đơn trách nhiệm — B)
  - **Open/Closed Principle (OCP)** (Mở rộng mở, sửa đổi đóng — D)
  *(Loại: Global Variable Principle, Non-redundant Data Principle).*
- **Nguyên lý cốt lõi của Modularity (Tính mô-đun)** (Slide 103): **Encapsulation**, **Decoupling**, **Reusable components** → **A, C, E**.
- **Cohesion (Độ gắn kết)** (Slide 147): **High cohesion** giúp hệ thống **dễ bảo trì và dễ hiểu hơn**.

## 5.2 Control Class & God Class (Anti-pattern)

- **Vai trò của Control class** (mô hình Entity–Boundary–Control) (Slide 55): **quản lý luồng xử lý giữa Boundary class và Entity class** (*manages the workflow between boundary and entity classes*) — không định nghĩa UI, không lưu trữ dữ liệu trực tiếp, không chuyên về bảo mật.
- **Đặc trưng của 'God Class'** (Slide 68):
  - **A.** Tập trung quyền điều khiển quá nhiều khía cạnh của chương trình (*Centralizes the control of many aspects*).
  - **B.** Có quá nhiều trách nhiệm, vi phạm nguyên lý Single Responsibility (*Has too many responsibilities, violating SRP*).
  *(Loại: dùng Factory Pattern, hỗ trợ liên kết lỏng, tuân thủ OCP).*

## 5.3 Vai trò Design Pattern & Chi tiết từng Pattern

- **Vai trò chính của Design Pattern với yêu cầu phi chức năng (NFR)** (Slide 66): cung cấp các giải pháp đã được kiểm chứng để **cải thiện chất lượng hệ thống như hiệu năng và khả năng mở rộng** (*performance and scalability*).
- **Các Design Pattern xuất hiện trong 150 câu:**

| Pattern | Ý chính nhận diện | Slide |
| :--- | :--- | :--- |
| **Factory Pattern** | Hỗ trợ Open-Closed Principle: mở cho mở rộng, đóng với sửa đổi (tạo đối tượng không cần sửa code dùng) | Slide 14, 109 |
| **Strategy Pattern** | Đóng gói các thuật toán/hành vi thay đổi; chọn thuật toán hiệu quả, độc lập với client | Slide 26 (B), 104 (A) |
| **Observer Pattern** | Thông báo khi đối tượng khác thay đổi; hệ thống sự kiện phân tán; đăng ký/hủy động; interface tách rời Subject–Observer (liên kết lỏng, KHÔNG phải liên kết chặt) | Slide 10 (A,B,E), 53 (A), 109 (A) |
| **Mediator Pattern** | Tập trung hóa giao tiếp giữa các thành phần qua đối tượng trung gian | Slide 39 |
| **Bridge Pattern** | Tách abstraction khỏi implementation (A); tăng linh hoạt khi hoán đổi các implementation khác nhau (B) | Slide 65 (A, B) |
| **Proxy Pattern** | Đóng vai trò placeholder kiểm soát quyền truy cập tới đối tượng khác, bổ sung bảo mật/chức năng | Slide 115 (A), 142 (A) |

> **Liên hệ Slide (1–150):** Slide 10, 14, 26, 39, 53, 55, 59, 65, 66, 68, 103, 104, 109, 115, 142, 147.

> **Mẹo nhớ nhanh:**
> - **God Class** (Slide 68) = **A, B** (quá nhiều quyền + vi phạm SRP).
> - **Bridge Pattern** (Slide 65) = **A, B** (tách abstraction–implementation + hoán đổi).
> - **Proxy Pattern** (Slide 115, 142) = từ khóa **placeholder / control access** → **A**.
> - **Control class** (Slide 55) = **workflow between boundary and entity** → **A**.
> - **Strategy Pattern:** trong SU26-RE (Slide 26) là **B** (chọn giữa 4 pattern), còn trong SP26-RE (Slide 104) là **A** (hỏi lợi ích của Strategy).
