# 5. Nguyên lý thiết kế OO, Control/God Class & Design Patterns

## 5.1 Nguyên lý thiết kế lớp, Modularity & Cohesion

- **Nguyên lý thiết kế lớp (Movie shop):** Encapsulation (A), Single Responsibility Principle (B), Open/Closed Principle (D) (SU26-FE Q9 — **A, B, D**).
- **Modularity:** giúp quản lý độ phức tạp bằng cách chia nhỏ hệ thống thành các thành phần dễ quản lý (SP26-FE Q4 — **A**); 3 nguyên lý cốt lõi là Encapsulation, Decoupling, Reusable components (SP26-RE Q3 — **A, C, E**).
- **Cohesion:** độ gắn kết cao giúp hệ thống dễ bảo trì và dễ hiểu hơn (SP26-RE Q47 — **A**).

## 5.2 Control Class & God Class

- **Control Class:** quản lý luồng xử lý giữa Boundary class và Entity class (SU26-FE Q5 — **A**).
- **God Class:** tập trung kiểm soát quá nhiều khía cạnh (A) và có quá nhiều trách nhiệm, vi phạm SRP (B) (SU26-FE Q18 — **A, B**).

## 5.3 Design Patterns xuất hiện trong 200 câu SWE202c

| Pattern | Ý chính nhận diện | Câu hỏi & Đáp án |
| :--- | :--- | :--- |
| **Nhóm Pattern phổ biến** | Singleton; Factory; Decorator | SP26-FE Q9 (**A, B, C**) |
| **Factory Pattern** | Hỗ trợ Open-Closed Principle; tái sử dụng code bằng cách tạo đối tượng không chỉ định lớp cụ thể | SU26-RE Q14 (**A**), SP26-FE Q6 (**A**), Q35 (**A**) |
| **Strategy Pattern** | Đóng gói thuật toán/hành vi thay đổi; chọn thuật toán lúc runtime; độc lập với client | SU26-RE Q26 (**B**), SP26-RE Q4 (**A**), SP26-FE Q22 (**A, B, D**) |
| **Observer Pattern** | Thông báo khi đối tượng khác thay đổi; đăng ký/hủy động; liên kết lỏng (không phải liên kết chặt) | SU26-RE Q10 (**A, B, E**), SU26-FE Q3 (**A**), SP26-RE Q9 (**A**) |
| **Mediator Pattern** | Tập trung hóa giao tiếp giữa các thành phần qua trung gian | SU26-RE Q39 (**A**) |
| **Bridge Pattern** | Tách abstraction khỏi implementation; hoán đổi implementation linh hoạt | SU26-FE Q15 (**A, B**) |
| **Proxy Pattern** | Làm placeholder kiểm soát truy cập đối tượng khác, thêm bảo mật/chức năng | SP26-RE Q15 (**A**), Q42 (**A**) |

> **Mẹo nhớ nhanh:** Thấy **Commonly recognized design patterns** (SP26-FE Q9) = **A, B, C** (*Singleton, Factory, Decorator*). Thấy **Strategy Pattern true statements** (SP26-FE Q22) = **A, B, D**.
