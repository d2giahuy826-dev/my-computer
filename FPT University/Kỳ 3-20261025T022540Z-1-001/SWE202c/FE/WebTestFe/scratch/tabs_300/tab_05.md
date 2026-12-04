# 5. Kiến trúc, Cohesion & Coupling, Control/God Class & Design Patterns

## 5.1 Kiến trúc hệ thống & Phân biệt Module vs Subsystem (SWE201c)

- **Architecture:** là khái niệm chỉ **cấu trúc tổng thể và cách tổ chức nền tảng của hệ thống phần mềm** (*overall structure and fundamental organization*) (SWE201c-RE Q50 — **C**).
- **Mô hình kiến trúc cho hệ thống có tập khái niệm rất phức tạp được dùng rộng rãi qua nhiều nhóm chức năng** (SWE201c-RE Q5 — **B** theo bảng đáp án; lưu ý trong lý thuyết *blackboard* cũng hay được nhắc tới, hãy kiểm tra theo giáo trình của lớp).
- **Khác biệt giữa Subsystems và Modules** (SWE201c-RE Q35 — **C. All of the answers**): Subsystems có thể độc lập chứa business logic và giao tiếp với subsystems khác, còn modules thì không thể độc lập như vậy.
- **Information Hiding (Che giấu thông tin):** ví dụ hàm sort **không tiết lộ thuật toán sắp xếp nào đang được dùng** (SWE201c-RE Q11 — **A**).

## 5.2 Cohesion & Coupling (Trọng tâm rất hay thi ở SWE201c!)

### Bảng phân loại Cohesion (Độ gắn kết bên trong 1 module)

| Mức độ Cohesion | Các loại cụ thể trong đề | Slide & Đáp án |
| :--- | :--- | :--- |
| **Strong cohesion (Mạnh — tốt nhất)** | **Object, functional** | SWE201c-RE Q3 (**C**), SWE201c-FE Q23 (**C**) |
| **Medium cohesion (Trung bình)** | **Communicational, sequential** | SWE201c-RE Q8 (**C**) |
| **Weak cohesion (Yếu)** | **Temporal cohesion** (các đoạn code khác nhau được kích hoạt cùng lúc) | SWE201c-RE Q45 (**D**), SWE201c-FE Q37 (**C** — *least desirable*) |
| **Định nghĩa Cohesion** | Mức độ mọi thứ bên trong một module gắn kết/khớp với nhau (*how well everything within a module fits together*); mức độ các thành phần thuộc về nhau (*degree to which elements belong together*); mục tiêu là **High cohesion** | SWE201c-RE Q13 (**B**), Q34 (**E**); SWE201c-FE Q21 (**A**), Q48 (**B**), Q50 (**A**) |

### Bảng phân loại Coupling (Mức độ phụ thuộc giữa các module)

| Mức độ Coupling | Các loại cụ thể trong đề | Slide & Đáp án |
| :--- | :--- | :--- |
| **Tight coupling (Chặt — xấu)** | **Content; Common; External** (ví dụ: 2 module A & B dùng chung dữ liệu/biến toàn cục = **Tight common coupling**) | SWE201c-RE Q2 (**A**), Q10 (**B**) |
| **Loose coupling (Lỏng — tốt)** | **Data; Message; None** (lỏng nhất khi chỉ truyền tham số/thông điệp = **Loose message coupling**? Lưu ý theo bảng đáp án SWE201c-RE Q42 là **C. Loose message coupling**) | SWE201c-FE Q35 (**C**), SWE201c-RE Q42 (**C**) |
| **Định nghĩa Coupling** | Phân tích **mức độ các module khác phải thay đổi theo khi một module bị sửa** | SWE201c-RE Q49 (**C**) |

- **Lý do giảm thiểu side effects trong methods** (SWE201c-FE Q31 — **B**): giảm tải nhận thức và giảm lỗi (*Reduce cognitive load and errors*).

## 5.3 Nguyên lý OO, Control Class, God Class & Design Patterns

- **Nguyên lý thiết kế lớp:** Encapsulation, SRP, OCP (SU26-FE Q9 — **A, B, D**); Modularity: Encapsulation, Decoupling, Reusable components (SP26-RE Q3 — **A, C, E**).
- **Control Class:** quản lý luồng xử lý giữa Boundary và Entity (SU26-FE Q5 — **A**).
- **God Class:** tập trung điều khiển quá nhiều khía cạnh + vi phạm SRP (SU26-FE Q18 — **A, B**).
- **Các Design Patterns xuất hiện trong 300 câu:**
  - **Nhóm Pattern phổ biến được công nhận** (SP26-FE Q9 — **A, B, C**): **Singleton; Factory; Decorator**.
  - **Các thành phần được mô tả trong một Design Pattern** (SWE201c-FE Q27 — **D. All of the others** — tên, vấn đề, giải pháp, hệ quả).
  - **Factory Pattern:** hỗ trợ Open-Closed (SU26-RE Q14, SP26-FE Q6 — **A**), tái sử dụng code bằng cách tạo đối tượng không cần chỉ định lớp cụ thể (SP26-FE Q35 — **A**).
  - **Strategy Pattern:** đóng gói thuật toán hoán đổi được, chọn ở runtime (SU26-RE Q26 — **B**, SP26-RE Q4 — **A**, SP26-FE Q22 — **A, B, D**).
  - **Observer Pattern:** thông báo khi thay đổi, liên kết lỏng; **Subject** giữ vai trò **thông báo cho observers khi trạng thái của nó thay đổi** (SWE201c-RE Q38 — **B**). **Phát biểu SAI về Observer** (SWE201c-FE Q39 — **A**): *"Subject cannot pass an instance of itself to Observer (circular dependencies)"*.
  - **Mediator:** trung gian giao tiếp (SU26-RE Q39 — **A**).
  - **Bridge:** tách abstraction khỏi implementation (SU26-FE Q15 — **A, B**).
  - **Proxy:** làm placeholder kiểm soát truy cập đối tượng khác (SP26-RE Q15, Q42 — **A**).

> **Mẹo nhớ nhanh SWE201c về Cohesion & Coupling:**
> - **Strong cohesion** = *Object, functional* (**C**); **Medium** = *Communicational, sequential* (**C**); **Tight coupling** = *Content, Common, External* (**B**); **Loose coupling** = *Data, Message, None* (**C**).
> - **Module dùng chung global variable** = **Tight common coupling** (**A**).
> - **Giấu thuật toán sort** = **Information Hiding** (**A**).
