# 11. Mẹo nhận biết đáp án nhanh (200 câu SWE202c)

*Áp dụng cho cả 4 bộ đề môn **SWE202c** (Slide 1–201): `SU26-RE`, `SU26-FE`, `SP26-RE`, `SP26-FE`.*

## 11.1 Quy luật chữ cái đáp án cực kỳ rõ nét

1. **Câu chọn 1 đáp án (Single choice):** có tới **~82% câu rơi vào phương án A** (100/122 câu 1 đáp án trong 4 bộ đề đều là **A**!).
2. **Câu chọn nhiều đáp án ("Select...", "Identify..."):** **100% các câu nhiều đáp án trong cả 4 bộ đề SWE202c đều chứa chữ A**! Các tổ hợp phổ biến nhất là:
   - **A, B, C** (nhiều nhất)
   - **A, B, D** hoặc **A, B, E**
   - **A, B** (khi chọn 2) hoặc **A, C, E** / **A, C, D**

## 11.2 Danh sách ĐẦY ĐỦ 20 câu 1 đáp án NGOẠI LỆ (không phải A) trong 200 câu SWE202c

Chỉ cần nhớ riêng nhóm ngoại lệ này là bạn gần như làm chủ toàn bộ 200 câu SWE202c:

| Bộ đề & Câu | Từ khóa nhận diện câu hỏi | Đáp án |
| :--- | :--- | :--- |
| SU26-RE Q16 | Movie shop – *understanding customer behavior* | **B** (Customer segmentation) |
| SU26-RE Q24 | UML – *how generalization be represented* | **C** (Solid line + hollow arrowhead) |
| SU26-RE Q26 | *managing varying algorithm implementations* | **B** (Strategy Pattern) |
| SU26-RE Q38 | *role of extension points in a use case* | **D** (optional paths) |
| SU26-RE Q47 | *defining preconditions and postconditions* | **D** (initial state & expected outcomes) |
| SU26-RE Q48 | *significance of software engineering* | **D** (framework for organizing, planning...) |
| SU26-FE Q8 | *identifying and describing actors* | **C** (Use case diagram) |
| SU26-FE Q27 | *challenge posed by generative AI to society* | **B** (Lack of transparency) |
| SU26-FE Q30 | *grouping related functionalities into use cases* | **B** (Identifying common goals) |
| SU26-FE Q32 | *purpose of constraints in UML class diagrams* | **B** (Specify conditions & rules) |
| SU26-FE Q42 | *assessing risk impact on project scope* | **C** (Risk assessment workshop) |
| SP26-RE Q17 | *scenario where system responds & changes state* | **C** (Use Case Scenario) |
| SP26-RE Q20 | *purpose of constraints in UML class diagrams* | **B** (Specify conditions & rules) |
| SP26-RE Q21 | *significance of understanding software engineering* | **D** (framework for organizing, planning...) |
| SP26-RE Q30 | *State machine diagrams in movie shop* | **C** (visualization of states & transitions) |
| SP26-RE Q44 | *role of extension points in a use case* | **D** (optional paths) |
| SP26-FE Q13 | *purpose of estimation techniques* | **B** (Predict project size and duration) |
| SP26-FE Q15 | *analysis method for customer behavior (movie shop)* | **B** (Customer segmentation) |
| SP26-FE Q16 | *concept of a user story* | **B** (feature from end-user perspective) |
| SP26-FE Q21 | *approach starting with overall design then breaking down* | **C** (Top-down approach) |

## 11.3 Bốn quy tắc loại trừ nhanh phương án nhiễu

1. **Loại từ khóa CỰC ĐOAN / TUYỆT ĐỐI:** *all, solely, only, always, never, completely, guarantee, ensure 100%, eliminate all, at any cost, replacing all human*.
2. **Loại hành động TIÊU CỰC / BỎ QUY TRÌNH:** *ignoring, skipping, avoiding, without review, reducing comments, outdated, obfuscate, ad-hoc, assuming all correct, immediately coding before requirements*.
3. **Loại phương án LỆCH VAI / LỆCH PHA:** *UI color, marketing, sales, product price, hardware upgrades, DBA designing UI, Network Engineer picking languages, DB schema trong Use case spec*.
4. **Ưu tiên phương án TRUNG TÍNH, CÂN BẰNG:** *provides a framework, ensures consistency, facilitates communication/collaboration, aligns with user expectations, iterative, clear and specific, scalability, maintainability*.
