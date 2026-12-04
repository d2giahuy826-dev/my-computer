# 6. Kiểm thử phần mềm & Gỡ lỗi (Testing & Debugging)

## 6.1 Testing vs Debugging & Các mức kiểm thử

- **Testing vs Debugging** (Slide 20, 30): Testing để **phát hiện lỗi**, còn Debugging để **tìm nguyên nhân và sửa lỗi** (Testing diễn ra trước Debugging).
- **Unit testing** (Slide 93, 110): tập trung kiểm thử **từng thành phần riêng lẻ** (*individual components*), không đánh giá yêu cầu nghiệp vụ hay kiểm thử tải trên production.
- **Acceptance testing** (Slide 34, 112): nguyên tắc quan trọng nhất là **đảm bảo phù hợp với kỳ vọng và nhu cầu của người dùng / nghiệp vụ** (*alignment with user expectations*).

## 6.2 Black-box vs White-box vs Regression Testing

- **So sánh 3 loại kiểm thử (Slide 69 — đáp án A, B, D):**
  - **Black-box testing:** tập trung vào input–output mà **không cần biết mã nguồn bên trong** (Slide 69); **xác minh đầu ra so với kết quả mong đợi** (Slide 128); dùng để **xác thực yêu cầu nghiệp vụ** (Slide 119).
  - **White-box testing:** kiểm thử **logic và cấu trúc bên trong của mã nguồn** (*internal logic and structure*) (Slide 69, 105).
  - **Regression testing:** đảm bảo **những thay đổi code gần đây không làm hỏng các chức năng đang hoạt động** (Slide 69, 97) — không chỉ làm ở cuối chu kỳ.

## 6.3 Kỹ thuật thiết kế Test Case & Gỡ lỗi

- **Boundary testing (kiểm thử biên)** (Slide 2): phát hiện lỗi ở **rìa các miền giá trị đầu vào** (*edges of input ranges*).
- **Equivalence partitioning** (Slide 36): chia đầu vào thành vùng hợp lệ/không hợp lệ (A), giảm số test case mà giữ độ phủ (B), xác định điều kiện biên (E).
- **Basis path testing (Flow graph):**
  - Yếu tố then chốt: **số đường đi độc lập** trong flow graph (*number of independent paths*) (Slide 9, 99).
  - **Trình tự thực hiện chuẩn (Slide 137):** Draw flow graph → Determine cyclomatic complexity → Execute test paths.
- **Loop testing (kiểm thử vòng lặp)** (Slide 57 — đáp án **A, C**): cần xem xét **điều kiện vào/ra của vòng lặp** (*entry and exit conditions*) và **khởi tạo biến lặp** (*initialization of loop variables*).
- **Thực hành tìm và sửa bug trong chương trình** (Slide 84 — đáp án **A, B, C**):
  - Dùng **breakpoints** để kiểm tra luồng thực thi.
  - **Code review** bởi đồng nghiệp.
  - Ghi **log** đầu ra để lần vết lỗi.
  *(Loại: bỏ qua cảnh báo nhỏ, giảm comment trong code).*

> **Liên hệ Slide (1–150):** Slide 2, 9, 20, 30, 34, 36, 57, 69, 84, 93, 97, 99, 105, 110, 112, 119, 128, 137.

> **Mẹo nhớ nhanh:**
> - **Loop testing** (Slide 57): chỉ quan tâm **điều kiện biên của vòng lặp + khởi tạo biến** → **A, C** (không quan tâm UI hay performance).
> - **Tìm & sửa bug** (Slide 84): 3 cái tích cực đầu tiên (Breakpoints, Peer review, Logging) → **A, B, C**.
> - **Phân biệt Black/White/Regression** (Slide 69): loại C ("only done at the end") và E ("White box = functional") → **A, B, D**.
