# 7. Chất lượng mã nguồn, Code Review, QA & Metrics

## 7.1 Refactoring & Lập trình phòng thủ

- **Refactoring** (Slide 31): cải thiện cấu trúc bên trong mà không đổi hành vi: **Extract Method**, **Rename Variable**, **Remove Duplicated Code** *(loại: Increase Indentation Depth, Obfuscate Code)*.
- **Lập trình phòng thủ (Defensive programming)** (Slide 50): **Input validation**, **Error handling**, **Use of assertions** *(loại: Code obfuscation, Execution time optimization)*.
- **Thực hành viết Java sạch, dễ bảo trì** (Slide 131): dùng **tên biến có ý nghĩa** (*Using meaningful variable names*).
- **Giải pháp quản lý hệ thống phần mềm lớn** (Slide 28): **Modularity**, **Version control**, **Continuous integration** *(chọn 3 đáp án: A, B, D)*.

## 7.2 Code Review, Chất lượng quy trình & QA Standards

- **Thành phần chính tham gia Code Review** (Slide 89 — chọn 2 đáp án **A, B**): **Code author** (tác giả code) và **Peer reviewers** (đồng nghiệp review) — không phải khách hàng ngoài, marketing hay PM.
- **Trọng tâm của Code Review hiệu quả** (Slide 113): **Code readability and maintainability** (khả năng đọc hiểu và bảo trì).
- **Yếu tố ảnh hưởng chất lượng quy trình & con người** (Slide 17): **Effective communication** và **Continuous training and development** (A, B).
- **Lợi ích từ chiến lược chất lượng qua Review & Quản lý cấu hình** (Slide 56): **nâng cao sự phối hợp/cộng tác giữa các thành viên** (*Enhanced collaboration among team members*).
- **Ý nghĩa của việc thiết lập Standards trong QA** (Slide 98, 135): **đảm bảo tính nhất quán và độ tin cậy của chất lượng phần mềm** (*ensure consistency and reliability in software quality*) — không loại bỏ debugging hay đảm bảo thành công.
- **Mục tiêu thiết kế cho chất lượng phần mềm (Design goals)** (Slide 46, 148): hướng tới mục tiêu **nâng cao độ tin cậy và hiệu năng** (*enhancing reliability and performance*), bám sát yêu cầu stakeholder.

## 7.3 Thước đo chất lượng (Metrics)

- **Các chỉ số đo chất lượng phần mềm** (Slide 33): **Defect density** (A), **Code churn rate** (C), **Mean time to failure** (E) *(loại: Market share growth, Employee satisfaction index)*.
- **Lý do chính sử dụng Metrics trong đo lường và kiểm soát chất lượng** (Slide 78, 150): **cung cấp dữ liệu định lượng về hiệu năng/chất lượng phần mềm** (*provide quantitative data on software performance*).

> **Liên hệ Slide (1–150):** Slide 17, 28, 31, 33, 46, 50, 56, 78, 89, 98, 113, 131, 135, 148, 150.

> **Mẹo nhớ nhanh:**
> - **Code review participants** (Slide 89): chỉ có người viết và người đọc → **A, B** (*Code author & Peer reviewers*).
> - **Metrics** (Slide 78, 150): cứ tìm chữ **quantitative data** (dữ liệu định lượng) → **A**.
> - **Standards in QA** (Slide 98, 135): tìm **consistency and reliability** → **A** (loại các đáp án "eliminate debugging", "guarantee success").
