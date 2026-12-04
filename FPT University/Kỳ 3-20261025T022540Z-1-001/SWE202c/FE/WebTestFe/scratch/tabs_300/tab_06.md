# 6. Kiểm thử phần mềm, Static Analysis & Gỡ lỗi

## 6.1 Testing vs Debugging & Điều kiện tiên quyết để Test

- **Testing vs Debugging:** Testing phát hiện lỗi; Debugging sửa lỗi (SU26-RE Q30, SP26-FE Q39 — **A**).
- **Những gì cần thiết trước khi kiểm thử đúng chuẩn** (SWE201c-RE Q12 — **C** theo bảng đáp án; lưu ý trong một số tài liệu chuẩn là *inputs, expected output, and an oracle* [B], hãy đối chiếu slide bài giảng nếu gặp lại câu này).
- **Example of validation** (SWE201c-FE Q19 — **A**): phần mềm được người dùng đón nhận tốt (*Software is well-received by the user*).
- **Các mức kiểm thử:** Unit (từng thành phần riêng lẻ — SU26-FE Q43, SP26-RE Q10), Black-box (hành vi/output, xác thực business reqs — SP26-RE Q19, Q28, SP26-FE Q11), White-box (logic & cấu trúc bên trong — SP26-RE Q5), Regression (thay đổi code mới không làm hỏng chức năng cũ — SU26-FE Q47), Acceptance (phù hợp kỳ vọng người dùng / nghiệp vụ — SU26-RE Q34, SP26-FE Q12).

## 6.2 Kỹ thuật thiết kế Test Case, Đánh giá Test & Static Analysis

- **Boundary testing:** lỗi ở rìa miền giá trị (SU26-RE Q2 — **A**).
- **Equivalence partitioning:** phân vùng hợp lệ/không hợp lệ, giảm số test case mà giữ độ phủ, xác định điều kiện biên (SU26-RE Q36 — **A, B, E**).
- **Basis path testing (Flow graph):** số đường đi độc lập (SU26-RE Q9, SU26-FE Q49, SP26-FE Q10 — **A**); trình tự: Draw flow graph → Determine cyclomatic complexity → Execute test paths (SP26-RE Q37 — **A**).
- **Loop testing:** xem xét *Entry and exit conditions* + *Initialization of loop variables* (SU26-FE Q7, SP26-FE Q45 — **A, C**).
- **Đánh giá hiệu quả của Test Cases** (SP26-FE Q37 — **A, B, D**):
  - Đánh giá độ phủ mã (*Assess code coverage*).
  - Đối chiếu kết quả thực tế với kỳ vọng (*Review outcomes vs expected*).
  - Phân tích thời gian chạy và mức dùng tài nguyên (*Analyze execution time and resource usage*).
- **Static Analysis (Phân tích tĩnh — SWE201c):**
  - Các loại lỗi chính mà Static Analysis phát hiện được (SWE201c-FE Q8 — **A, C, D**): **Unused variables**, **Duplicated code**, **Memory leaks**.
  - Lỗi sẽ **vẫn chưa được phát hiện** nếu **component** chứa lỗi đó không bao giờ được sử dụng (*if the erroneous component is never used*) (SWE201c-FE Q6 — **A**).

## 6.3 Gỡ lỗi & Code Coverage

- **Tìm và sửa bug trong chương trình** (SU26-FE Q34 — **A, B, C**): Breakpoints, Peer code review, Logging outputs.
- **Lưu ý về Code Coverage** (SWE201c-RE Q21): ngay cả những bài test đạt tiêu chí code coverage vẫn có thể là bài test kém chất lượng (*Tests which meet the code coverage criteria can still be poor tests*).

> **Mẹo nhớ nhanh:**
> - **Static analysis** (201-FE Q8) = **A, C, D** (*Unused variables, Duplicated code, Memory leaks*).
> - **Evaluating test cases** (SP26-FE Q37) = **A, B, D** (*Code coverage, Expected outcomes, Execution time & resource*).
> - **Loop testing** (SU26-FE Q7, SP26-FE Q45) = luôn là **A, C**.
