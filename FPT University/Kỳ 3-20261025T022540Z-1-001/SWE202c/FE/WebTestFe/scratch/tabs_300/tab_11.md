# 11. Mẹo nhận biết đáp án nhanh (Phân biệt SWE202c vs SWE201c)

*Lưu ý quan trọng: 200 câu đầu (`SWE202c`) và 100 câu sau (`SWE201c`) có cách ra đề **khác hẳn nhau**. Dùng đúng chiến lược cho từng môn sẽ tránh mất điểm oan.*

## 11.1 Chiến lược riêng cho nhóm đề SWE202c (200 câu: SU26-RE, SU26-FE, SP26-RE, SP26-FE)

1. **Quy luật chữ A áp đảo:**
   - Trong câu chọn **1 đáp án**, khoảng **82% rơi vào A**.
   - Trong câu chọn **nhiều đáp án**, gần như **100% có A** (hay gặp nhất là **A, B, C** | **A, B, D** | **A, B, E**).
2. **Chỉ cần thuộc 20 câu 1 đáp án NGOẠI LỆ (không phải A) trong cả 200 câu SWE202c:**

| Bộ đề & Câu | Từ khóa câu hỏi | Đáp án |
| :--- | :--- | :--- |
| SU26-RE Q16 | Movie shop – *customer behavior and preferences* | **B** (Customer segmentation) |
| SU26-RE Q24 | UML – *how generalization be represented* | **C** (Solid line + hollow arrowhead) |
| SU26-RE Q26 | *managing varying algorithm implementations* | **B** (Strategy Pattern) |
| SU26-RE Q38 / SP26-RE Q44 | *role of extension points in a use case* | **D** (optional paths) |
| SU26-RE Q47 | *defining preconditions and postconditions* | **D** (initial state & expected outcomes) |
| SU26-RE Q48 / SP26-RE Q21 | *significance of software engineering* | **D** (framework for organizing, planning...) |
| SU26-FE Q8 | *identifying and describing actors* | **C** (Use case diagram) |
| SU26-FE Q27 | *challenge posed by generative AI to society* | **B** (Lack of transparency) |
| SU26-FE Q30 | *grouping related functionalities into use cases* | **B** (Identifying common goals) |
| SU26-FE Q32 / SP26-RE Q20 | *constraints in UML class diagrams* | **B** (Specify conditions & rules) |
| SU26-FE Q42 | *assessing risk impact on project scope* | **C** (Risk assessment workshop) |
| SP26-RE Q17 | *scenario where system responds & changes state* | **C** (Use Case Scenario) |
| SP26-RE Q30 | *State machine diagrams in movie shop* | **C** (visualization of states & transitions) |
| SP26-FE Q13 | *purpose of estimation techniques* | **B** (Predict project size and duration) |
| SP26-FE Q15 | *analysis method for customer behavior (movie shop)* | **B** (Customer segmentation) |
| SP26-FE Q16 | *concept of a user story* | **B** (feature from end-user perspective) |
| SP26-FE Q21 | *approach starting with overall design then breaking down* | **C** (Top-down approach) |

## 11.2 Chiến lược riêng cho nhóm đề SWE201c (100 câu: SU26-RE & SU26-FE)

**CẢNH BÁO:** Trong 100 câu `SWE201c`, đáp án **rải đều cả A, B, C, D, E** (đặc biệt rất nhiều câu chọn **B** hoặc **C**). **KHÔNG áp dụng mẹo chọn A** cho SWE201c! Thay vào đó, hãy nhận diện bằng các cụm từ khóa chuyên ngành dưới đây:

| Nhóm khái niệm SWE201c | Từ khóa nhận diện nhanh → Đáp án |
| :--- | :--- |
| **Cohesion (Độ gắn kết)** | *Strong* = **Object, functional** \| *Medium* = **Communicational, sequential** \| *Weak / Least desirable* = **Temporal** \| *Fits together / belong together* = **Cohesion** |
| **Coupling (Độ phụ thuộc)** | *Tight* = **Content, Common, External** (biến toàn cục = **Tight common**) \| *Loose* = **Data, Message, None** \| *Modules change when 1 module modified* = **Coupling** |
| **Cutover & Deployment** | *Full setup & install* = **Cold backup** \| *Running & ready* = **Warm standby** \| *Switch 2 environments* = **Blue-Green** \| *Deployment planning* = **Planned steps for installation** |
| **Mô hình phát triển** | *Overlap design & coding* = **Sashimi** \| *Parallel dev & test* = **V-Model** \| *Right side V-model* = **Project test & validation** \| *Determine objectives first* = **Spiral** \| *UP phase = req gathering* = **Elaboration** \| *NOT UP* = **Small simple project / Easy to understand** |
| **Lean & Lean Startup** | *Increase productivity* = **Reduce useless activity** \| *Defer commitment* = **Wait for enough info** \| *Establish Pull* = **Actual customer demand** \| *MVP cycle* = **Build (step 1), Learn (test assumptions), Innovation accounting (measure)** |
| **Scrum & XP & Kanban** | *Prioritize work* = **Product Owner** \| *15-min sync* = **Daily Scrum** \| *Burndown* = **Remaining work vs time** \| *Velocity* = **Work completed in sprint** \| *NOT Kanban* = **Daily stand-up** \| *XP can't estimate* = **Spike story** \| *2 devs 1 machine* = **Pair Programming** |
| **User Story & WRSPM** | *"Easy to use"* = **Not testable** \| *NOT 3C* = **Template** \| *WRSPM* = **World, Requirement, Specification, Program, Machine** \| *WRSPM purpose* = **Specifications meet requirements** |

## 11.3 Quy tắc loại trừ dùng chung cho cả 300 câu

1. **Loại phương án CỰC ĐOAN / TUYỆT ĐỐI:** *all, solely, only, always, never, completely, guarantee, 100%, eliminate all, at any cost, replacing all human*.
2. **Loại phương án TIÊU CỰC / BỎ QUY TRÌNH:** *ignoring, skipping, avoiding, without review, reducing comments, outdated, obfuscate, ad-hoc, assuming all correct*.
3. **Loại phương án LỆCH VAI / LỆCH PHA:** *UI color, marketing, sales, product price, hardware upgrades, DBA designing UI, DB schema trong Use case spec*.
4. **Cẩn thận các câu phủ định ("NOT", "FALSE", "LEAST desirable"):** ở `SWE201c` xuất hiện nhiều câu hỏi ngược như *NOT benefit of UP*, *NOT core of Kanban*, *NOT limitation of Waterfall*, *NOT true for Waterfall/V-model/Sashimi*, *LEAST desirable cohesion*, *Select the FALSE statement* — phải đọc kỹ chữ **NOT / FALSE / LEAST** trước khi chọn!
