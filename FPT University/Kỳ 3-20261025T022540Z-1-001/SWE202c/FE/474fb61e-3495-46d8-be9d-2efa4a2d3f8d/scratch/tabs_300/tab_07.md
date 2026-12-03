# 7. Chất lượng mã nguồn, Code Review, QA & Metrics

## 7.1 Refactoring, Lập trình phòng thủ & NFR

- **Refactoring:** Extract Method, Rename Variable, Remove Duplicated Code (SU26-RE Q31 — **A, B, D**).
- **Lập trình phòng thủ (Defensive programming):** nâng cao độ tin cậy bằng cách **xử lý các đầu vào bất ngờ một cách an toàn** (*enhance reliability by handling unexpected inputs gracefully*) (SP26-FE Q41 — **A**); dùng Input validation, Error handling, Assertions (SU26-RE Q50 — **A, B, E**).
- **Lý do giảm thiểu side effects trong methods** (SWE201c-FE Q31 — **B**): giảm tải nhận thức và giảm lỗi (*Reduce cognitive load and errors*).
- **Tác hại của việc trì hoãn kiểm soát chất lượng (QA) đến các giai đoạn muộn** (SWE201c-FE Q46 — **B**): **làm tăng việc sửa lại (rework) và nợ kỹ thuật (technical debt)**.
- **Cách đảm bảo phần mềm chất lượng cao trong Agile** (SWE201c-FE Q36 — **A**): **Code reviews + CI + Automated Testing**.
- **Java best practice cho code sạch:** Using meaningful variable names (SP26-RE Q31 — **A**).

## 7.2 Code Review, QA Standards & Metrics

- **Thành phần tham gia Code Review:** Code author + Peer reviewers (SU26-FE Q39 — **A, B**); trọng tâm là *Code readability and maintainability* (SP26-RE Q13 — **A**).
- **Các khía cạnh quan trọng của quy trình QA** (SP26-FE Q7 — **A, B**): **Regular audits** (kiểm toán/đánh giá định kỳ) và **Training programs** (chương trình đào tạo).
- **Cách Standards và Metrics đóng góp cho QA** (SP26-FE Q17 — **A**): cung cấp **các mốc chuẩn và phép đo** (*Provide benchmarks and measurements*).
- **Ý nghĩa của Standards trong QA:** đảm bảo tính nhất quán và độ tin cậy (SU26-FE Q48, SP26-RE Q35 — **A**).
- **Định nghĩa chất lượng phần mềm (Software quality)** (SWE201c-FE Q34 — **B**): gắn với **Reliability** (độ tin cậy) trong ngữ cảnh bộ câu hỏi SWE201c.
- **Metrics:** Defect density, Code churn rate, Mean time to failure (SU26-RE Q33, SP26-FE Q34 — **A, C, E**); mục đích sử dụng là cung cấp **dữ liệu định lượng** (SU26-FE Q28, SP26-RE Q50 — **A**).

> **Mẹo nhớ nhanh:**
> - **Metrics** (SU26-RE Q33, SP26-FE Q34): luôn chọn **A, C, E** (*Defect density, Code churn, MTTF*).
> - **QA process** (SP26-FE Q7): **A, B** (*Regular audits, Training programs*).
> - **Deferring quality controls** (201-FE Q46): **B** (*Increases rework and technical debt*).
