# 1. Kỹ thuật phần mềm, SDLC & Mô hình phát triển

## 1.1 Software Engineering vs Computer Science

- **Software Engineering (SE):** cung cấp **khung để tổ chức, lập kế hoạch và thực hiện dự án hiệu quả** (SU26-RE Q48, SP26-RE Q21).
- **Khác biệt với Computer Science (CS):** SE tập trung vào **ứng dụng thực tế trong phát triển phần mềm** (*practical application in development*) (SU26-FE Q13).
- **Mục đích của phân tích & thiết kế hệ thống:** tạo ra hệ thống hiệu quả, đáp ứng nhu cầu người dùng (SU26-RE Q40).
- **Thực hành cốt lõi trong SE:** Encapsulation, Iterative development, Requirement analysis (SU26-FE Q45).

## 1.2 SDLC, Cài đặt & Kiến trúc tổng quan

- **Thành phần cốt lõi của quy trình phát triển phần mềm** (SU26-FE Q25): Requirements gathering, Design & architecture, Implementation & coding, Testing & validation.
- **Hoạt động cốt lõi pha cài đặt (Implementation)** (SP26-RE Q26): Coding & integration + Testing & debugging.
- **Chiến lược triển khai giải pháp thực tế:** Incremental development, Modular design, CI & testing (SU26-FE Q14); đảm bảo **scalability** (SU26-RE Q21, SP26-FE Q36).
- **Top-down approach** (SP26-FE Q21 — **C**): bắt đầu từ thiết kế tổng thể rồi chia nhỏ dần xuống chi tiết.
- **Tỷ lệ thời gian khuyến nghị cho giai đoạn Requirements** (SWE201c-RE Q29 — **C**): **10%**.
- **Phase gates / Stage gates** (SWE201c-RE Q20 — **A, C**): mang lại **Improved risk management** (quản lý rủi ro tốt hơn) và **Enhanced project control** (kiểm soát dự án tốt hơn).

## 1.3 Các mô hình phát triển truyền thống & Lặp (SWE201c mở rộng)

| Mô hình | Đặc điểm & Câu hỏi trọng tâm trong đề | Đáp án |
| :--- | :--- | :--- |
| **Waterfall** | Tài liệu được tạo ra ở mỗi giai đoạn (*Documentation is produced in each phase*). KHÔNG phải hạn chế của Waterfall: *"It is not suitable for big projects"* (vì Waterfall thực ra dùng được cho dự án lớn, ổn định) | SWE201c-RE Q4 (**A**), SWE201c-FE Q30 (**D**) |
| **V-Model** | Cải tiến chính so với Waterfall: nhấn mạnh **phát triển và kiểm thử song song** (*parallel development and testing*). Vế phải V-model tập trung vào **Project test & validation** | SWE201c-FE Q9 (**B**), Q12 (**D**) |
| **Sashimi** | Chọn khi yêu cầu đã rõ, thiếu thời gian, muốn thiết kế gối đầu khi mới xong một phần yêu cầu và code gối đầu khi xong một phần thiết kế | SWE201c-RE Q18 (**A**) |
| **Bẫy chung Waterfall / V-model / Sashimi** | Phát biểu **SAI**: *"Good for a startup implementing a new idea new to market"* (không hợp ý tưởng mới chưa rõ) | SWE201c-FE Q42 (**C**) |
| **Incremental** | Phát triển từng phần tăng dần, thêm dần chức năng cho đến khi hoàn thiện hệ thống; phù hợp startup đã rõ yêu cầu, tech stack sẵn sàng và cần time-to-market nhanh; lợi thế: *Frequent feedback and adjustments* | SWE201c-RE Q25 (**C**), Q27 (**C**); SP26-FE Q27 (**A**) |
| **Spiral Model** | Bước đầu tiên mỗi vòng lặp: **Determine objectives** (C). Đầy đủ các bước trong mỗi vòng lặp: Define objectives/alternatives; Evaluate alternatives/risks; Develop and test prototype (**A, B, C**) | SWE201c-FE Q5 (**C**), Q40 (**A, B, C**) |
| **Throw-away vs Exploratory Prototyping** | *Throw-away* bắt đầu với yêu cầu chưa hiểu rõ; *Exploratory* bắt đầu với yêu cầu đã hiểu rõ | SWE201c-FE Q3 (**A**) |
| **Unified Process (UP)** | Đặc trưng cốt lõi: **Iterative development**. Pha **Elaboration** tập trung vào **Requirements Gathering**. KHÔNG phải lợi ích UP: *Easy to understand and implement*. KHÔNG dùng UP cho: *dự án rất nhỏ, đơn giản, đã rõ vấn đề & giải pháp* | SP26-RE Q45 (**A**); SWE201c-FE Q17 (**B**); SWE201c-RE Q6 (**C**), Q39 (**B**) |

## 1.4 Agile, Scrum, XP, Lean & Kanban

- **Agile:**
  - Lợi ích chính: thích ứng với thay đổi (*adaptability to changes*) (SU26-RE Q4); khả năng quản lý ưu tiên thay đổi (*ability to manage changing priorities*) (SWE201c-FE Q45 — **C**); hợp nhất với dự án **thường xuyên thay đổi nhu cầu khách hàng** (SWE201c-RE Q46 — **B**).
  - Nguyên lý & thực hành: Customer collaboration, Responding to change, Working software (SP26-RE Q6).
  - *Deliver working software frequently*: giao phần mềm thường xuyên lên một môi trường (không nhất thiết lúc nào cũng là production) để lấy phản hồi người dùng (SWE201c-RE Q41 — **B**).
  - *Working software is the primary measure of progress*: ví dụ 5/10 tính năng được giao = có tiến độ thực (SWE201c-FE Q47 — **A**).
  - Tình huống thể hiện Agile mindset: developer sẵn sàng sửa tính năng dù đã làm đúng spec nếu nó không đáp ứng nhu cầu người dùng (SWE201c-RE Q24 — **B**).
  - Thách thức khi áp dụng Agile so với mô hình dự đoán: **Difficulty in stakeholder collaboration** (SWE201c-FE Q32 — **C**).
- **Scrum:**
  - Là **framework** quản lý công việc nhấn mạnh tiến độ lặp (SU26-FE Q4, SP26-FE Q48).
  - 3 vai trò: Scrum Master, Product Owner, Development Team (SU26-RE Q49). Người **sắp xếp ưu tiên công việc** là **Product Owner** (SWE201c-RE Q15 — **D**).
  - **Product Backlog:** sắp xếp **quan trọng nhất ở trên cùng, ít quan trọng nhất ở dưới** (SWE201c-RE Q43 — **C**).
  - **Daily Scrum:** buổi đồng bộ **15 phút** (SWE201c-RE Q37 — **C**).
  - **Sprint Planning:** hoạt động chính là **Capacity determination** (xác định năng lực đội) (SWE201c-RE Q19, SWE201c-FE Q4 — **A**).
  - **Retrospective:** nhìn lại vòng lặp cũ để cải tiến quy trình (SU26-RE Q23, SU26-FE Q29, SP26-FE Q14).
  - Cách tiếp cận tài liệu của Scrum: làm **tài liệu cần thiết đủ để hỗ trợ phát triển và sử dụng** (SWE201c-FE Q49 — **B**).
- **XP (Extreme Programming):**
  - Thực hành **Whole Team**: làm việc cùng nhau để đạt cam kết; có đủ kỹ năng cần thiết trong nhóm; nhiệt huyết và đam mê (SWE201c-FE Q15 — **A, B, C**).
  - **Pair Programming:** code được viết bởi 2 lập trình viên trên cùng 1 máy (SWE201c-FE Q38 — **A**).
  - Khi nhóm XP **không thể ước lượng một story**: tạo một **spike story** để nghiên cứu và hiểu rõ hơn (SWE201c-FE Q2 — **D**).
- **Lean & Lean Startup:**
  - **Lean** tăng năng suất bằng cách: **giảm các hoạt động vô ích** (*reducing useless activity*) đang đè nặng lên nhóm (SWE201c-RE Q14, Q48 — **C**).
  - **Defer commitment (Trì hoãn cam kết):** chỉ ra quyết định sau khi có đủ thông tin từ việc cân nhắc các phương án (SWE201c-RE Q23 — **C**).
  - **Establish Pull:** làm việc dựa trên **nhu cầu thực tế của khách hàng** (*actual customer demand*) (SWE201c-RE Q32 — **A**).
  - **Lean Startup (MVP):** gắn với vòng lặp **Build – Measure – Learn** (bước đầu tiên = **Build** [SWE201c-FE Q33 — **B**]; bước kiểm định giả định bằng thử nghiệm = **Learn** [SWE201c-RE Q16 — **C**]; đo lường tiến độ & học hỏi đã xác thực = **Innovation accounting** [SWE201c-FE Q24 — **B**]; phương pháp gắn với MVP = **Lean Startup** [SWE201c-FE Q10 — **C**]).
- **Kanban:**
  - Thuộc tính cốt lõi của Kanban: Limit WIP, Measure & Manage Flow, Make Process Policies Explicit, Use Models...
  - **KHÔNG phải** thuộc tính cốt lõi của Kanban: **Daily stand-up** (SWE201c-RE Q33 — **A**).

> **Mẹo nhớ nhanh SWE201c:** Thấy **Sashimi** = gối đầu design & coding (Q18=A); **Velocity** = đo lượng việc xong trong sprint (D); **Burndown** = công việc còn lại theo thời gian; **Kanban NOT core** = Daily stand-up (A); **UP NOT benefit** = Easy to understand (C); **XP không ước lượng được** = spike story (D); **Lean Startup** = Build (B), Learn (C), Innovation accounting (B).
