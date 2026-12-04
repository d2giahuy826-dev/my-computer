# 2. Waterfall, Agile và Scrum

## 2.1 Agile

Agile là cách tiếp cận lặp và tăng dần: chia công việc thành các vòng lặp ngắn, giao sản phẩm chạy được sớm, lấy phản hồi và điều chỉnh. Lợi ích chính là **khả năng thích ứng với thay đổi**. Agile **không** đảm bảo giao hàng đúng hạn, và cũng không có nghĩa là bỏ hết tài liệu hay chốt toàn bộ yêu cầu từ đầu.

Bốn giá trị của Tuyên ngôn Agile (2001): cá nhân và tương tác hơn quy trình và công cụ; phần mềm chạy được hơn tài liệu đầy đủ; hợp tác với khách hàng hơn đàm phán hợp đồng; phản hồi thay đổi hơn bám theo kế hoạch.

## 2.2 Waterfall (mô hình thác nước) và so sánh với Agile

Waterfall là mô hình **tuần tự**: các giai đoạn yêu cầu, thiết kế, cài đặt, kiểm thử, triển khai và bảo trì nối tiếp nhau, giai đoạn trước hoàn tất (và được duyệt) thì mới sang giai đoạn sau. Yêu cầu được chốt gần như toàn bộ ngay từ đầu, tài liệu chi tiết, khách hàng chủ yếu tham gia ở đầu và cuối dự án. Biến thể phổ biến là **V-model**, gắn mỗi giai đoạn phát triển với một mức kiểm thử tương ứng.

- **Ưu điểm:** cấu trúc rõ ràng, dễ lập kế hoạch và ước lượng ngân sách, tài liệu đầy đủ, dễ kiểm soát tiến độ; phù hợp dự án yêu cầu ổn định, ràng buộc pháp lý hoặc an toàn chặt chẽ.
- **Nhược điểm:** khó thay đổi yêu cầu giữa chừng và tốn kém; lỗi hoặc hiểu sai yêu cầu bị phát hiện muộn; khách hàng chỉ thấy sản phẩm ở cuối; rủi ro dồn về giai đoạn kiểm thử.

| Tiêu chí | Waterfall | Agile |
| :--- | :--- | :--- |
| Cách tiến hành | Tuần tự theo giai đoạn | Lặp ngắn (sprint), giao dần |
| Yêu cầu | Chốt sớm, ít đổi | Chào đón thay đổi |
| Phản hồi khách hàng | Chủ yếu ở cuối | Liên tục sau mỗi vòng lặp |
| Tài liệu | Nhiều, chi tiết | Vừa đủ, ưu tiên phần mềm chạy được |
| Phát hiện lỗi | Muộn | Sớm |
| Phù hợp với | Yêu cầu rõ, ổn định, ràng buộc chặt | Yêu cầu chưa rõ, hay thay đổi |

> **Liên hệ đề thi**
> Không có câu nào hỏi riêng về Waterfall, nhưng Câu 4 (lợi ích của Agile) chính là sự đối lập với Waterfall: Agile thích ứng thay đổi, còn "detailed upfront requirements" và "increased documentation" là đặc trưng của cách làm kiểu Waterfall nên bị loại.

## 2.3 Scrum

| Thành phần | Nội dung |
| :--- | :--- |
| Vai trò (3) | **Product Owner:** quản lý và sắp xếp ưu tiên Product Backlog, đại diện nhu cầu khách hàng.<br>**Scrum Master:** giúp nhóm áp dụng Scrum, gỡ trở ngại.<br>**Development Team:** tự tổ chức, tạo ra bản tăng trưởng sản phẩm. |
| Sự kiện | Sprint; Sprint Planning (lập kế hoạch và giao việc cho sprint); Daily Scrum (họp ngắn hằng ngày); Sprint Review (trình bày kết quả); **Retrospective** (nhìn lại để cải tiến quy trình). |
| Artifact | Product Backlog; Sprint Backlog; Increment. |

> **Bẫy thường gặp**
> Project Coordinator và Quality Assurance Manager **không** phải vai trò chính thức của Scrum. Retrospective không dùng để giao việc (đó là Sprint Planning), không đánh giá cá nhân, và không chốt user story (việc của backlog refinement).

## 2.4 Kanban và XP (kiến thức mở rộng)

- **Kanban:** bảng trực quan các cột trạng thái, giới hạn số việc đang làm (WIP limit), không bắt buộc sprint.
- **XP:** nhấn mạnh thực hành kỹ thuật như lập trình cặp, TDD, tích hợp liên tục, refactoring.

> **Liên hệ đề thi**
> Câu 4, 23, 49.
