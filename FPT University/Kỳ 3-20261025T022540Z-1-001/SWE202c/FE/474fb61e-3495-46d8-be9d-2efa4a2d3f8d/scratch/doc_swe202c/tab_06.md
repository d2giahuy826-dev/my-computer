# 6. Kiểm thử phần mềm & Gỡ lỗi (Testing & Debugging)

## 6.1 Testing vs Debugging & Các mức kiểm thử

- **Testing vs Debugging:** Testing phát hiện lỗi; Debugging sửa lỗi (SU26-RE Q30, SP26-FE Q39 — **A**).
- **Unit testing:** tập trung từng thành phần riêng lẻ (*individual components*) (SU26-FE Q43, SP26-RE Q10 — **A**).
- **Black-box testing:** kiểm thử input–output không cần biết code bên trong, kiểm tra đầu ra vs kỳ vọng, xác thực yêu cầu nghiệp vụ (SP26-RE Q19, Q28, SP26-FE Q11 — **A**).
- **White-box testing:** kiểm tra logic và cấu trúc bên trong của mã (SP26-RE Q5 — **A**).
- **Regression testing:** đảm bảo thay đổi code mới không ảnh hưởng xấu chức năng cũ (SU26-FE Q47 — **A**).
- **Acceptance testing:** đảm bảo ứng dụng đáp ứng kỳ vọng người dùng / yêu cầu nghiệp vụ (SU26-RE Q34, SP26-FE Q12 — **A**).
- **Hành động khi triển khai kiểm thử phần mềm** (SP26-FE Q20 — **A, B, D**): mục tiêu test rõ ràng, công cụ phù hợp, review test kỹ lưỡng.

## 6.2 Kỹ thuật thiết kế & Đánh giá Test Case

- **Boundary testing:** phát hiện lỗi ở rìa miền giá trị đầu vào (SU26-RE Q2 — **A**).
- **Equivalence partitioning:** phân vùng hợp lệ/không hợp lệ, giảm số test case giữ độ phủ, xác định điều kiện biên (SU26-RE Q36 — **A, B, E**).
- **Basis path testing (Flow graph):** số đường đi độc lập (SU26-RE Q9, SU26-FE Q49, SP26-FE Q10 — **A**); trình tự: Draw flow graph → Determine cyclomatic complexity → Execute test paths (SP26-RE Q37 — **A**).
- **Loop testing:** điều kiện vào/ra của vòng lặp + khởi tạo biến lặp (SU26-FE Q7, SP26-FE Q45 — **A, C**).
- **Đánh giá hiệu quả của Test Cases** (SP26-FE Q37 — **A, B, D**): Assess code coverage; Review outcomes vs expected; Analyze execution time and resource usage.
- **Tìm và sửa bug:** Breakpoints, Peer code review, Logging outputs (SU26-FE Q34 — **A, B, C**).

> **Mẹo nhớ nhanh:** **Loop testing** (SU26-FE Q7, SP26-FE Q45) luôn là **A, C**. **Evaluating test cases** (SP26-FE Q37) và **Implementing tests** (SP26-FE Q20) đều là **A, B, D**.
