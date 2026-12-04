# 2. Quản lý dự án, Kế hoạch, Ước lượng, Rủi ro & Thay đổi

## 2.1 Vai trò Project Manager & Các vai trò lập kế hoạch

- **Project Manager (PM):** điều phối công việc và hoạt động giữa các thành viên (SU26-RE Q13, SP26-RE Q8).
- **Các vai trò đóng góp vào Project Planning thành công** (SU26-FE Q17, SP26-RE Q18 — **A, B, C**): PM đảm bảo mục tiêu dự án; BA thu thập & định nghĩa yêu cầu; QA đảm bảo sản phẩm đạt chuẩn.

## 2.2 Kế hoạch dự án, Scope, Velocity & Burndown Chart

- **Mục đích kế hoạch dự án:** tạo khung có cấu trúc cho lập lịch và phân bổ nguồn lực (SU26-RE Q11, SP26-RE Q1).
- **Thành phần nền tảng của Software Project Plan** (SP26-RE Q38 — **A, B, D**): Timeline & milestones, Cost estimation, Risk management strategy. Riêng thành phần mô tả timeline & milestones là **Schedule Management Plan** (SP26-FE Q5 — **A**).
- **Quản lý phạm vi (Scope) & yêu cầu IT** (SU26-FE Q20 — **A, B, D**): xác định rõ mục tiêu, gắn kết stakeholder suốt vòng đời, rà soát và cập nhật phạm vi định kỳ.
- **Just enough, just in time trong Agile Planning** (SWE201c-RE Q28 — **B**): lập kế hoạch **mức cao cho các bản phát hành (releases)** và **chi tiết cho công việc hằng ngày (daily tasks)**.
- **Planning Poker** (SWE201c-FE Q14 — **A**): kiểu ước lượng trong đó từng người ước lượng riêng rồi thảo luận để đạt đồng thuận (*individual estimates then discuss to consensus*).
- **Relative sizing vs Absolute sizing trong Agile** (SWE201c-FE Q20 — **A**): dễ so sánh giữa các task giúp **cải thiện độ chính xác ước lượng** (*easier comparison improves estimation accuracy*).
- **Velocity trong Agile Planning** (SWE201c-RE Q26 — **D**): đo **lượng công việc nhóm hoàn thành trong một sprint** (*amount of work completed by a team in a sprint*).
- **Burndown Chart / Sprint Burndown Chart:** biểu đồ hiển thị **lượng công việc còn lại theo thời gian** (*remaining work versus time*) (SWE201c-RE Q31 — **C**, Q40 — **B**; SWE201c-FE Q11 — **B**).
- **Giảm thời gian chu kỳ phát triển (dev cycle time) mà không giảm chất lượng** (SWE201c-RE Q36 — **A, B, C**): tinh gọn giao tiếp (*streamlining communication*), dùng công cụ tự động (*automation tools*), ưu tiên công việc hiệu quả (*effective task prioritization*).

## 2.3 Kỹ thuật ước lượng & Đánh giá rủi ro

- **Mục đích chung của kỹ thuật ước lượng (Estimation techniques)** (SP26-FE Q13 — **B**): **dự đoán quy mô và thời lượng dự án** (*Predict project size and duration*).
- **Analogous estimation:** so sánh với dự án tương tự trước đây (SU26-RE Q19 — **A**).
- **Đánh giá rủi ro (Risk assessment):** đánh giá khả năng xảy ra và tác động (SU26-RE Q35 — **A**). Yếu tố thể hiện rõ nhất tác động rủi ro là **hệ quả tiềm ẩn lên các cột mốc dự án** (*Potential consequences on project milestones*) (SP26-FE Q19 — **A**).
- **Thực hành tốt nhất đánh giá tác động rủi ro lên phạm vi dự án** (SU26-FE Q42 — **C**): tổ chức **risk assessment workshop**.

## 2.4 Change Management vs Version Control

- **Change management:** tập trung vào **quy trình** và hỗ trợ **chuyển đổi mượt mà** khi cập nhật phần mềm (SU26-FE Q26, SP26-RE Q39, Q41 — **A**).
- **Version control:** tập trung vào **lịch sử mã nguồn** (SU26-FE Q26, SP26-RE Q41 — **A**).

> **Mẹo nhớ nhanh:**
> - Trong **SP26-FE**, câu mục đích ước lượng (Q13) là **B** (*Predict project size and duration*).
> - Trong **SWE201c**, thấy **Burndown** luôn chọn phương án có chữ **remaining work** (công việc còn lại); thấy **Velocity** chọn **work completed in a sprint**.
