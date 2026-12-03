# 10. Generative AI, Prompting & Đạo đức AI

## 10.1 Ứng dụng Generative AI trong Lập trình & Phân tích dữ liệu

- **Ứng dụng của GenAI trong lập trình** (Slide 18, 41): tự động hóa tác vụ lặp lại, sinh mã từ user story, tối ưu mã hiện có *(không thay thế hoàn toàn lập trình viên, không đảm bảo chính xác 100%, không bỏ được debug)*.
- **GenAI vs Traditional AI** (Slide 123): **Generative AI tạo ra nội dung mới**; còn **Traditional AI tập trung vào nhận diện mẫu** (*pattern recognition*).
- **Cách AI / Data Analytics hỗ trợ ra quyết định kinh doanh** (Slide 81, 125): **phân tích tập dữ liệu lớn để đưa ra thông tin chi tiết có thể hành động từ các mẫu và xu hướng** (*actionable insights from patterns and trends*).
- **Cách ChatGPT hỗ trợ lập trình Java** (Slide 132): **giải thích khái niệm lập trình và hỗ trợ debug code** (*explaining programming concepts and debugging code*).

## 10.2 Prompting & Đánh giá đầu ra AI

- **Yếu tố then chốt để đánh giá hiệu quả của Prompt** (Slide 83): **tính rõ ràng và mức độ liên quan của prompt tới nhiệm vụ** (*Clarity and relevance of the prompts to the intended task*) — không phải độ dài ngắn nhất hay từ vựng phức tạp.
- **Kỹ thuật Prompt hiệu quả khi dùng GenAI để code** (Slide 90 — đáp án **A, B, E**):
  - **A.** Đưa hướng dẫn rõ ràng, cụ thể (*Providing clear and specific instructions*).
  - **B.** Xác định rõ ngữ cảnh và ràng buộc của bài toán (*Defining context and constraints*).
  - **E.** Tinh chỉnh prompt lặp đi lặp lại dựa trên kết quả (*Iteratively refining prompts based on output*).
  *(Loại: ngôn ngữ mơ hồ, tránh đưa ví dụ).*
- **Đánh giá & tinh chỉnh đầu ra do AI sinh ra** (Slide 61 — đáp án **A, B, E**):
  - **A.** Kiểm thử đầu ra với kịch bản thực tế (*Testing outputs against real-world scenarios*).
  - **B.** Lặp lại chỉnh sửa theo phản hồi chuyên gia miền (*Iterating based on feedback from domain experts*).
  - **E.** So sánh đầu ra với các chuẩn đánh giá (*Comparing outputs with established benchmarks*).
  *(Loại: mặc định đúng hết, vứt bỏ ngay mà không phân tích).*

## 10.3 Đạo đức AI & Tuân thủ quy định

- **Các vấn đề đạo đức khi triển khai AI** (Slide 29, 43, 45): **Bias** (thiên kiến thuật toán), **Privacy & data protection** (quyền riêng tư & bảo vệ dữ liệu), **Job displacement & economic impacts** (mất việc làm & tác động kinh tế), **Transparency** (minh bạch), **Accountability** (trách nhiệm giải trình).
- **Thách thức lớn mà Generative AI đặt ra cho xã hội** (Slide 77): **Lack of transparency in decision-making** (thiếu minh bạch trong ra quyết định — đáp án **B**).
- **Ý nghĩa của tuân thủ pháp lý (Regulatory compliance) trong hệ thống AI** (Slide 143): **đảm bảo tuân thủ các tiêu chuẩn pháp luật và hướng dẫn đạo đức** (*adherence to legal standards and ethical guidelines*).

> **Liên hệ Slide (1–150):** Slide 18, 29, 41, 43, 45, 61, 77, 81, 83, 90, 123, 125, 132, 143.

> **Mẹo nhớ nhanh:**
> - **Prompting & Evaluating AI** (Slide 61, 90) đều rơi vào mẫu **A, B, E** (cả hai câu đều có C, D mang nghĩa tiêu cực như *assuming all correct / discarding without analysis / ambiguous / avoiding examples*).
> - **Thách thức GenAI với xã hội** (Slide 77): chọn **B (Lack of transparency)** — nhớ đây là câu hiếm không phải A!
