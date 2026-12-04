# 5. Kiểm thử, Static Analysis, QA & Triển khai (Cutover, Blue-Green)

## 5.1 Kiểm thử, Validation & Static Analysis

- **Example of validation** (FE Q19 — **A**): phần mềm được người dùng đón nhận tốt (*Software is well-received by the user*).
- **Necessary before proper testing** (RE Q12 — **C** theo bảng đáp án; đối chiếu thêm giáo trình với phương án *inputs, expected output, and an oracle*).
- **Static Analysis (Phân tích tĩnh):**
  - Các loại lỗi chính phát hiện được (FE Q8 — **A, C, D**): **Unused variables**, **Duplicated code**, **Memory leaks**.
  - Lỗi sẽ **không được phát hiện** nếu **component** chứa lỗi không bao giờ được sử dụng (FE Q6 — **A**).
- **Bẫy về Code Coverage** (RE Q21 — **B**): trong câu chọn phát biểu SAI về CI/CD & Testing, nhớ rằng *Continuous Integration cảnh báo developer khi build/test lỗi nhưng KHÔNG tự xóa code đã commit* là phát biểu được đánh dấu sai trong key (đồng thời *Tests which meet code coverage criteria can still be poor tests* là phát biểu đúng).

## 5.2 Chất lượng phần mềm & QA trong Agile

- **Định nghĩa chất lượng phần mềm** (FE Q34 — **B**): **Reliability** (độ tin cậy).
- **Đảm bảo phần mềm chất lượng cao trong Agile** (FE Q36 — **A**): **Code reviews + CI + Automated Testing**.
- **Tác hại của việc trì hoãn kiểm soát chất lượng (QA) đến giai đoạn muộn** (FE Q46 — **B**): **làm tăng rework và technical debt**.

## 5.3 Triển khai (Deployment), Cutover & Blue-Green

- **Yếu tố then chốt khi lập kế hoạch Deployment** (FE Q1 — **C**): **các bước đã được lên kế hoạch cho việc cài đặt** (*The planned steps for installation*).
- **Blue-Green Deployment** (RE Q30 — **A**): chuyển đổi qua lại giữa **hai môi trường** (Blue & Green) để giảm downtime.
- **Cutover Strategies:**
  - **Cold backup** (RE Q1 — **C**): máy thay thế mới ở trạng thái *ready for a **full setup and install*** (chưa chạy sẵn, phải setup toàn bộ).
  - **Warm standby** (FE Q25 — **B**): máy thay thế đang ***running** and ready for installation* (đang chạy sẵn).
