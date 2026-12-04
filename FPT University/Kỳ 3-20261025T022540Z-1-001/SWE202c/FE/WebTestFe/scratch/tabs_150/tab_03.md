# 3. Phân tích, Mô hình hóa & Xác thực yêu cầu

## 3.1 Thu thập & Phân tích yêu cầu

- **Hoạt động thiết yếu khi phân tích yêu cầu:** tương tác trực tiếp với người dùng cuối để thu thập yêu cầu chi tiết (*engaging with end users to gather detailed requirements*) (Slide 51, 128).
- **Nhận diện & hiểu yêu cầu trong tài liệu** (Slide 25): phân tích nhu cầu stakeholder, rà soát nội dung tài liệu, kiểm tra tính nhất quán.
- **Thực hành trong phân tích yêu cầu** (Slide 37, 114): phỏng vấn stakeholder, vẽ use case diagram, viết user story chi tiết *(không phải thiết kế DB schema hay viết unit test)*.
- **Bước quan trọng khi xây dựng yêu cầu kiểm thử được (testable requirements) từ problem statement** (Slide 60): xác định các chức năng chính cần có (*Identifying key functionalities needed*).
- **Yêu cầu phi chức năng (Non-functional requirements):** chú trọng **chỉ số hiệu năng hệ thống** (*System performance metrics*) (Slide 91) — không phải UI design hay tên stakeholder.

## 3.2 Đảm bảo tính nhất quán, Sửa lỗi & Xác thực yêu cầu

- **Xác thực (Validation) yêu cầu hiệu quả** (Slide 7, 22, 140):
  - Review thường xuyên với stakeholder / Peer review.
  - Đảm bảo yêu cầu rõ ràng, không mơ hồ.
  - Tổ chức workshop xác thực yêu cầu.
  - Phân tích truy vết (*traceability analysis*) và dùng công cụ tự động.
- **Phương pháp kiểm thử dùng để xác thực yêu cầu nghiệp vụ (business requirements)** (Slide 119): **Black box testing**.
- **Sửa các lỗi phổ biến trong đặc tả yêu cầu** (Slide 52, 102):
  - Thực hiện review và chỉnh sửa kỹ lưỡng (*thorough reviews and revisions*).
  - Đảm bảo mọi yêu cầu đều kiểm thử được (*testable*).
  - Dùng ngôn ngữ rõ ràng, nhất quán (*clear and consistent language*).
  *(Ghi chú: Slide 52 chọn A, B, D; Slide 102 bản rút gọn chọn A).*
- **Đảm bảo yêu cầu thu thập được nhất quán và hiệu quả** (Slide 62): giao tiếp thường xuyên với stakeholder, kiểm tra chéo với thành viên nhóm (*cross-verification*), tích hợp vòng phản hồi (*feedback loops*).

## 3.3 Requirements Worksheet & Kỹ thuật mô hình hóa yêu cầu

- **Requirements Worksheet** (Slide 3): giúp tổ chức & ghi nhận yêu cầu có hệ thống, theo dõi thay đổi yêu cầu theo thời gian, hỗ trợ giao tiếp trong nhóm *(không thay thế đặc tả kỹ thuật, không loại bỏ trao đổi với stakeholder)*.
- **Kỹ thuật mô hình hóa yêu cầu chính (Requirements modeling techniques)** (Slide 88):
  - **Use Case Modeling** (A)
  - **Entity-Relationship Diagrams** (B)
  - **Class Diagrams** (E)
  *(Loại: Code Refactoring, Automated Testing).*
- **Mục tiêu thiết kế chất lượng:** phải bám sát **yêu cầu của stakeholder** (Slide 46).

> **Liên hệ Slide (1–150):** Slide 3, 7, 22, 25, 37, 46, 51, 52, 60, 62, 88, 91, 102, 114, 119, 128, 140.

> **Mẹo nhớ nhanh:** Thấy *requirements* luôn chọn các ý có từ khóa **stakeholder / end users, review, traceability, clear/consistent, testable**. Thấy **Modeling techniques** (Slide 88) loại ngay *Refactoring* và *Testing* (vì đó là pha code/test) → còn **A, B, E**.
