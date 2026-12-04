# 4. Kiến trúc, Cohesion & Coupling, Information Hiding & Design Patterns

## 4.1 Kiến trúc hệ thống, Module vs Subsystem & Information Hiding

- **Architecture** (RE Q50 — **C**): khái niệm chỉ **cấu trúc tổng thể và cách tổ chức nền tảng của hệ thống phần mềm** (*overall structure and fundamental organization*).
- **Online banking system** được mô hình hóa tốt nhất bằng: **Client-Server Model** (FE Q26 — **C**).
- **Mô hình cho hệ thống có tập khái niệm rất phức tạp được dùng rộng rãi qua nhiều nhóm chức năng:** RE Q5 đáp án theo key là **B**.
- **Khác biệt giữa Subsystems và Modules** (RE Q35 — **C. All of the answers**): Subsystems có thể độc lập chứa business logic và giao tiếp với subsystems khác, còn modules thì không thể độc lập như vậy.
- **Information Hiding:** hàm sort **không tiết lộ thuật toán sắp xếp nào được dùng** (RE Q11 — **A**).

## 4.2 Cohesion (Độ gắn kết bên trong một module)

| Nội dung hỏi | Đáp án chuẩn | Câu hỏi |
| :--- | :--- | :--- |
| **Strong cohesion (2 loại mạnh nhất)** | **Object, functional** | RE Q3 (**C**), FE Q23 (**C**) |
| **Medium cohesion (2 loại trung bình)** | **Communicational, sequential** | RE Q8 (**C**) |
| **Weak cohesion / LEAST desirable** | **Temporal cohesion** (các đoạn code kích hoạt cùng lúc) / *Functionality which occurs around the same time* | RE Q45 (**D**), FE Q37 (**C**) |
| **Định nghĩa Cohesion** | *How well everything within a module fits together* \| *Degree to which elements of a module belong together* \| Mục tiêu là **High cohesion** | RE Q13 (**B**), Q34 (**E**); FE Q21 (**A**), Q48 (**B**), Q50 (**A**) |

## 4.3 Coupling (Mức độ phụ thuộc giữa các module)

| Nội dung hỏi | Đáp án chuẩn | Câu hỏi |
| :--- | :--- | :--- |
| **Tight coupling (3 loại chặt — xấu)** | **Content; Common; External** | RE Q10 (**B**) |
| **2 module dùng chung global data/variable** | **Tight common coupling** | RE Q2 (**A**) |
| **Loose coupling (3 loại lỏng — tốt)** | **Data; Message; None** | FE Q35 (**C**) |
| **Loosest coupling (truyền tham số / thông điệp)** | **Loose message coupling** (theo key RE Q42) | RE Q42 (**C**) |
| **Định nghĩa Coupling** | Phân tích mức độ các module khác phải thay đổi theo khi một module bị sửa | RE Q49 (**C**) |

- **Giảm thiểu side effects trong methods** (FE Q31 — **B**): giảm tải nhận thức và giảm lỗi (*Reduce cognitive load and errors*).

## 4.4 Design Patterns trong SWE201c

- **Các thành phần được mô tả trong một Design Pattern** (FE Q27 — **D. All of the others**).
- **Observer Pattern:**
  - Vai trò chính của **Subject** (RE Q38 — **B**): **thông báo cho observers khi trạng thái của nó thay đổi** (*notifies observers when its state changes*).
  - Phát biểu **SAI** (FE Q39 — **A**): *"Subject cannot pass an instance of itself to Observer (circular dependencies)"*.
