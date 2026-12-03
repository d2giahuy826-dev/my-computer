# 9. Dữ liệu, Phân tích nghiệp vụ (Movie Shop) & Chatbot

## 9.1 Bối cảnh bài toán Cửa hàng phim (Movie Shop)

| Nội dung hỏi trong đề | Đáp án chuẩn | Slide |
| :--- | :--- | :--- |
| Hành động thiết yếu khi phân tích & thiết kế hệ thống cửa hàng phim | Identifying user requirements; Creating detailed use case diagrams; Conducting system testing and validation (**A, C, E**) | Slide 8 |
| Phương pháp phân tích hiểu hành vi & sở thích khách hàng | **Customer segmentation analysis** (**B**) | Slide 16 |
| Khái niệm quản lý dữ liệu khách hàng & giao dịch hằng ngày | Database Normalization; Data Integrity; Data Security (**A, B, C** — loại Data Mining, Data Warehousing) | Slide 42 |
| Chiến lược kiểm soát tồn kho hiệu quả khi cho thuê phim theo mùa | **Just-In-Time (JIT) inventory** (**A**) | Slide 86 |
| Yếu tố then chốt khi phân tích & thiết kế cửa hàng phim | Customer demographics; Inventory turnover rates; Seasonal demand fluctuations (**A, B, D**) | Slide 116 |
| Kỹ thuật kiểm thử chấp nhận (Acceptance testing) cho movie shop | Alignment with user expectations (**A**) | Slide 34 |
| Kỹ thuật kiểm thử chấp nhận cụ thể (SP26) | User story validation; Scenario-based testing; Stakeholder feedback sessions (**A, B, E**) | Slide 112 |
| Giá trị của State machine diagram cho movie shop | Clear visualization of system states and transitions (**C**) | Slide 130 |

## 9.2 Decision Tree & Rule-based Chatbot

- **Thành phần của Decision Tree (Cây quyết định)** (Slide 73 — đáp án **A, B, C**):
  - **Nodes:** biểu diễn đặc trưng hoặc quyết định.
  - **Edges:** biểu diễn kết quả nhánh tại một nút.
  - **Leaves:** biểu diễn quyết định cuối cùng hoặc dự đoán.
  *(Loại: Layers [của neural network], Clusters [của clustering]).*
- **Các lớp chính trong Rule-based Chatbot** (Slide 107): lớp **xử lý đầu vào của người dùng và sinh phản hồi dựa trên tập luật định sẵn** (*Process user inputs and generate responses based on predefined rules*).

> **Liên hệ Slide (1–150):** Slide 8, 16, 34, 42, 73, 86, 107, 112, 116, 130.

> **Mẹo nhớ nhanh:**
> - Thấy *Movie shop + inventory* (Slide 86) → **A (JIT)**.
> - Thấy *Movie shop + customer behavior* (Slide 16) → **B (Customer segmentation)**.
> - Thấy *Decision tree* (Slide 73) → loại *Layers* và *Clusters* → còn **A, B, C (Nodes, Edges, Leaves)**.
