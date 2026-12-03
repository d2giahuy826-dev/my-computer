# 3. Yêu cầu phần mềm, WRSPM, User Story & Design Thinking

## 3.1 Thu thập, Phân tích & Đảm bảo tính nhất quán yêu cầu

- **Hoạt động thiết yếu khi phân tích yêu cầu:** tương tác với người dùng cuối để thu thập yêu cầu chi tiết (SU26-FE Q1, SP26-FE Q28 — **A**).
- **Hoạt động chính khi nắm bắt yêu cầu hệ thống (capturing system requirements)** (SP26-FE Q32 — **A**): xác định tương tác người dùng (*Defining user interactions*).
- **Áp dụng yêu cầu để dự án thành công** (SP26-FE Q46 — **A, B, C**): Prioritizing (sắp xếp ưu tiên), Validating against objectives (xác thực theo mục tiêu), Tracking changes (theo dõi thay đổi).
- **Yêu cầu then chốt để dự án thành công (Use case development)** (SP26-FE Q1 — **A**): đặc tả rõ ràng, chi tiết để mọi stakeholder đều hiểu (*Clear and detailed specifications all stakeholders understand*).
- **Requirements Worksheet:** thu thập yêu cầu cần xét nhu cầu stakeholder, tuân thủ pháp lý/quy định, tính khả thi triển khai (SP26-FE Q50 — **A, B, D**; SWE201c-RE Q1 — **C**? Lưu ý: ở Slide 201 [SP26-FE Q50] là A, B, D; ở Slide 1–50 SU26-RE Q3 là A, B, E).
- **Kỹ thuật mô hình hóa yêu cầu:** Use Case Modeling, ERD, Class Diagrams (SU26-FE Q38 — **A, B, E**).

## 3.2 Xác thực (Validation) & Phân biệt User Requirement vs System Specification

- **Bước quan trọng để xác thực yêu cầu đầy đủ** (SP26-FE Q2 — **A**): rà soát yêu cầu kỹ lưỡng (*Conducting a thorough requirements review*).
- **Các hành động xác thực yêu cầu hiệu quả:** Peer reviews, Traceability analysis, Automated validation tools (SU26-RE Q22, SP26-FE Q40 — **A, B, E**).
- **Khác biệt giữa User Requirement và System Specification** (SWE201c-RE Q44 — **C**): *User requirements* tập trung vào **hệ thống cần làm gì** (*what the system should do*), còn *System specifications* **ràng buộc cách hệ thống đáp ứng các nhu cầu đó** (*constrain how the system will meet those needs*).
- **Ví dụ Functional vs Non-functional Requirement (NFR):**
  - **Functional requirement:** *"Users must be able to log in with a username and password"* (SWE201c-FE Q44 — **A**).
  - **Non-functional requirement (Hiệu năng):** *"The system should respond within 2 seconds"* (SWE201c-FE Q18 — **B**), tập trung vào *System performance metrics* (SU26-FE Q41 — **A**).
  - **Non-functional requirement (Bảo mật):** *"Encrypt sensitive data with AES-256"* (SWE201c-RE Q7 — **B** — các phương án khác như reset password, add user, generate report đều là functional).

## 3.3 Mô hình WRSPM, User Story (3C) & Design Thinking (SWE201c)

- **WRSPM stands for** (SWE201c-FE Q28 — **B**): **World, Requirement, Specification, Program and Machine**.
- **Mục đích của mô hình WRSPM** (SWE201c-RE Q22, SWE201c-FE Q22 — **A**): đảm bảo **đặc tả đáp ứng đúng yêu cầu** (*specifications meet the requirements*).
- **User Story:**
  - Khái niệm User Story (SP26-FE Q16 — **B**): mô tả đơn giản một tính năng dưới góc nhìn người dùng cuối (*Simple description of a feature from an end-user perspective*).
  - **3 thành phần cốt lõi (3 C's):** **Card, Conversation, Confirmation** → **Template** KHÔNG phải thành phần cốt lõi (SWE201c-RE Q17 — **B**).
  - **Lỗi của User Story *"I want the software to be easy to use"*:** **It is not testable** (không kiểm thử được — SWE201c-RE Q9, Q47 — **B**).
- **Design Thinking — giai đoạn 'Define'** (SWE201c-FE Q29 — **A**): diễn đạt rõ bài toán/vấn đề bạn muốn giải quyết (*Articulating the problem you aim to solve*).

> **Mẹo nhớ nhanh:**
> - **User Story** trong SP26-FE Q16 = **B**; lỗi *"easy to use"* trong SWE201c = **B (*not testable*)**; thành phần KHÔNG có trong User Story = **B (*Template*)**.
> - **WRSPM** = *World, Requirement, Specification, Program, Machine* (**B**); mục đích = *specifications meet the requirements* (**A**).
> - **NFR bảo mật** (Q7) chọn cái nói về **mã hóa AES-256** (**B**), **NFR hiệu năng** (FE Q18) chọn **respond within 2 seconds** (**B**).
