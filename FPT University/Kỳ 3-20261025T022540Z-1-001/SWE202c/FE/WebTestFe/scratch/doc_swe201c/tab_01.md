# 1. Mô hình phát triển truyền thống & Lặp

## 1.1 Bảng tổng hợp các mô hình (Waterfall, V-Model, Sashimi, Incremental, Spiral, UP)

| Mô hình | Đặc điểm, Ưu/Nhược & Điều kiện áp dụng | Câu hỏi & Đáp án |
| :--- | :--- | :--- |
| **Waterfall** | Điểm hiệu quả hơn mô hình khác: **tài liệu được tạo ra ở mỗi giai đoạn** (*Documentation is produced in each phase*). KHÔNG phải hạn chế của Waterfall: *"It is not suitable for big projects"* (vì thực tế Waterfall dùng được cho dự án lớn, ổn định) | RE Q4 (**A**), FE Q43 (**A**), FE Q30 (**D**) |
| **V-Model** | Cải tiến chính so với Waterfall: nhấn mạnh **phát triển và kiểm thử song song** (*parallel development and testing*). Vế phải V-model tập trung vào **Project test & validation** | FE Q9 (**B**), FE Q12 (**D**) |
| **Sashimi** | Dùng khi yêu cầu đã rõ, thiếu thời gian: bắt đầu thiết kế khi mới xong một phần yêu cầu và bắt đầu code khi một phần thiết kế đã sẵn sàng (các pha gối đầu nhau) | RE Q18 (**A**) |
| **Bẫy chung Waterfall / V-model / Sashimi** | Phát biểu **SAI**: *"Good for a startup implementing a new idea new to market"* (3 mô hình này không phù hợp startup làm ý tưởng mới chưa rõ yêu cầu) | FE Q42 (**C**) |
| **Incremental** | Phát triển từng phần tăng dần, thêm dần các phần chức năng đến khi hoàn thiện toàn hệ thống; hợp startup đã rõ yêu cầu, tech stack sẵn sàng và time-to-market cấp thiết | RE Q25 (**C**), Q27 (**C**) |
| **Spiral Model** | Bước đầu tiên mỗi vòng lặp: **Determine objectives** (**C**). Các bước trong mỗi vòng lặp (select all): Define objectives/alternatives; Evaluate alternatives/risks; Develop and test prototype (**A, B, C**) | FE Q5 (**C**), FE Q40 (**A, B, C**) |
| **Throw-away vs Exploratory Prototyping** | *Throw-away* bắt đầu với yêu cầu chưa hiểu rõ (*poorly understood*); *Exploratory* bắt đầu với yêu cầu đã hiểu rõ (*well understood*) | FE Q3 (**A**) |
| **Unified Process (UP)** | Pha **Elaboration** tập trung chính vào **Requirements Gathering** (**B**). KHÔNG phải lợi ích UP: *Easy to understand and implement* (**C**). KHÔNG dùng UP cho: *dự án rất nhỏ, đơn giản, vấn đề & giải pháp đã rõ* (**B**) | FE Q17 (**B**), RE Q6 (**C**), RE Q39 (**B**) |

## 1.2 Phase Gates / Stage Gates

- **Lợi ích được công nhận của Phase gates / Stage gates** (RE Q20 — **A, C**): **Improved risk management** (quản lý rủi ro tốt hơn) và **Enhanced project control** (tăng cường kiểm soát dự án).

> **Mẹo nhớ nhanh:**
> - **Waterfall:** hay = *Documentation in each phase* (**A**); KHÔNG phải hạn chế = *not suitable for big projects* (**D**).
> - **Sashimi:** từ khóa *requirements well known, short on time, overlap design & coding* → **A**.
> - **Spiral:** bước 1 = *Determine objectives* (**C**); chọn tất cả các bước = **A, B, C**.
> - **UP:** *Elaboration* = *Requirements Gathering* (**B**); *NOT benefit* = *Easy to understand* (**C**); *NOT use* = *Very small, simple project* (**B**).
