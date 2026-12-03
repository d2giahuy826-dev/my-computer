# 1. Kỹ thuật phần mềm, SDLC & Mô hình phát triển

## 1.1 Software Engineering vs Computer Science

- **Software Engineering (SE):** cung cấp **khung để tổ chức, lập kế hoạch và thực hiện dự án hiệu quả** (Slide 48, 121). SE không chỉ là lập trình, không loại bỏ mọi rủi ro và không đảm bảo thành công.
- **Khác biệt với Computer Science (CS):** SE tập trung nhiều hơn vào **ứng dụng thực tế trong phát triển phần mềm** (*practical application in development*), không phải chỉ nghiên cứu lý thuyết ngôn ngữ, phần cứng hay chỉ test (Slide 63).
- **Mục đích của phân tích & thiết kế hệ thống:** tạo ra hệ thống hiệu quả, đáp ứng nhu cầu người dùng (Slide 40).
- **Thực hành cốt lõi trong SE:** Encapsulation (đóng gói), Iterative development (phát triển lặp), Requirement analysis (phân tích yêu cầu) — loại bỏ những ý vô lý như *quantum computing* hay *biological data processing* (Slide 95).

## 1.2 Vòng đời phát triển phần mềm (SDLC) & Giai đoạn cài đặt

- **Các thành phần cốt lõi của quy trình phát triển phần mềm** (Slide 75):
  1. Requirements gathering (thu thập yêu cầu)
  2. Design and architecture (thiết kế & kiến trúc)
  3. Implementation and coding (cài đặt & lập trình)
  4. Testing and validation (kiểm thử & xác thực)
  *(Loại bỏ: setting the product price, marketing and sales).*
- **Hoạt động cốt lõi trong pha cài đặt (Implementation phase)** (Slide 126): **Coding and integration** + **Testing and debugging**.
- **Chiến lược triển khai giải pháp thực tế:**
  - Áp dụng **Incremental development** (phát triển tăng dần), **Modular design** (thiết kế mô-đun), **Continuous integration & testing** (Slide 64).
  - Đảm bảo **khả năng mở rộng (scalability)** để chịu tải tăng (Slide 21); không chạy theo thẩm mỹ đơn thuần hay bỏ thư viện bên thứ ba.
  - **Phân tích chiến lược cài đặt hiệu quả:** Code review sessions, Pair programming, Utilizing design patterns (Slide 96, 133).

## 1.3 Agile, Scrum & Unified Process

- **Agile:**
  - Lợi ích chính: **khả năng thích ứng với thay đổi** (*increased adaptability to changes*) (Slide 4).
  - Nguyên lý & thực hành cốt lõi: **Customer collaboration** (cộng tác khách hàng), **Responding to change** (phản hồi thay đổi), **Working software** (phần mềm chạy được) (Slide 106).
- **Scrum:**
  - Mục đích của Scrum: là một **framework để quản lý công việc với tiến độ lặp** (*managing work with an emphasis on iterative progress*) — không phải ngôn ngữ lập trình, DBMS hay tool test (Slide 54).
  - **3 vai trò chính thức trong Scrum:** **Scrum Master**, **Product Owner**, **Development Team** (Slide 49). *Project Coordinator* và *Quality Assurance Manager* là bẫy sai.
  - **Retrospective meeting:** nhìn lại các vòng lặp đã qua để cải tiến quy trình tương lai (*reflect on past iterations and improve future processes*) — không phải để giao việc sprint sau hay đánh giá cá nhân (Slide 23, 79).
- **Unified Process (UP):** đặc trưng cốt lõi là **Iterative development** (phát triển lặp) (Slide 145).

> **Liên hệ Slide (1–150):** Slide 4, 17, 21, 23, 25, 37, 40, 48, 49, 54, 63, 64, 75, 79, 95, 96, 106, 121, 126, 133, 145.

> **Mẹo nhớ nhanh:** Thấy câu hỏi về giá trị của SE (Slide 48, 121) chọn **D** (*framework for organizing, planning, executing*). Thấy **Agile / Scrum / Unified Process** cứ tìm chữ *adaptability / iterative / collaboration / working software*. Thấy **Implementation strategies** (Slide 96, 133) luôn là **A, B, E** (*Code review, Pair programming, Design patterns*).
