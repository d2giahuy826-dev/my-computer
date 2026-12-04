# Mẹo Chọn Đáp Án Chung Nhất (SWE202c & SWE201c)

Tài liệu tóm tắt **ngắn gọn – thực chiến** các quy tắc đọc đề, loại trừ phương án nhiễu và bắt từ khóa chung nhất cho cả **SWE202c** và **SWE201c** (dùng được cho mọi bộ đề có xáo câu/đổi diễn đạt).

*Lưu ý nhỏ: Mẹo chỉ mang tính hỗ trợ tăng tốc độ nhận diện và loại trừ khi phân vân; luôn ưu tiên đọc kỹ yêu cầu câu hỏi, đặc biệt là các từ phủ định.*

---

## 1. Năm quy tắc vàng loại trừ nhiễu (Áp dụng cho mọi câu)

1. **Loại ngay từ khóa CỰC ĐOAN / TUYỆT ĐỐI:**
   - Gặp các cụm: **always, never, only, solely, completely, guarantee, ensure 100%, eliminate all, at any cost, replacing all human** → gần như chắc chắn **SAI**.
   - Lý do: Trong kỹ thuật phần mềm không có giải pháp nào "xóa sạch mọi rủi ro", "đảm bảo thành công 100%" hay "thay thế hoàn toàn con người".
2. **Loại ngay hành động TIÊU CỰC / BỎ QUA QUY TRÌNH:**
   - Gặp các cụm: **skip, ignore, avoid changes, without review, reducing comments, outdated, obfuscate, ad-hoc, assume all correct, immediately code before requirements** → **LOẠI**.
3. **Loại phương án LỆCH VAI / LỆCH PHA:**
   - Hỏi kỹ thuật phần mềm / Use case / QA mà đáp án nhắc tới: **màu sắc UI (UI color), thẩm mỹ (aesthetics), marketing, sales, giá bán (product price), nâng cấp phần cứng (hardware upgrades), DBA thiết kế UI, Network Engineer chọn ngôn ngữ lập trình, DB schema trong Use case spec** → **LOẠI**.
4. **Ưu tiên phương án TRUNG TÍNH, CÂN BẰNG & CÓ CẤU TRÚC:**
   - Đáp án đúng thường chứa giọng văn chuẩn mực, bao quát: **provides a structured framework, ensures consistency and reliability, facilitates communication/collaboration, aligns with user/stakeholder expectations, iterative, clear and specific, scalability, maintainability, readability**.
5. **Đọc thật kỹ các câu PHỦ ĐỊNH & CỰC TRỊ (`NOT`, `FALSE`, `LEAST`):**
   - Trước khi đọc đáp án A/B/C/D, hãy nhìn xem đề có chữ **NOT**, **FALSE**, **LEAST** hay không.
   - Với câu **NOT / FALSE**: chọn câu **đi ngược nguyên lý chuẩn** (hoặc khen sai chỗ, ví dụ *"Unified Process dễ hiểu và dễ áp dụng"* hoặc *"Waterfall không hợp dự án lớn"*).
   - Với câu **LEAST**: chọn phương án **kém mong muốn nhất** (ví dụ *Temporal cohesion*).
6. **Chú ý phương án `"All of the answers"` / `"All of the others"`:**
   - Đặc biệt trong **SWE201c**, nếu thấy phương án gộp tất cả này và kiểm tra nhanh thấy **từ 2 ý trở lên đều đúng** → xác suất rất cao đó là đáp án đúng.

---

## 2. Quy luật chữ cái đặc thù theo từng môn (Cực quan trọng)

| Môn học | Đặc điểm đáp án 1 lựa chọn | Đặc điểm câu nhiều lựa chọn (`Select 2/3...`) | Nguyên tắc nhớ nhanh |
| :--- | :--- | :--- | :--- |
| **SWE202c** | **~82% rơi vào A**. Chỉ có một nhóm ngoại lệ rơi vào **B, C, D**. | **100% có chứa A** (hay gặp nhất: **A, B, C**; **A, B, D**; **A, B, E**; ít hơn: **A, B**; **A, C**; **A, C, D**; **A, C, E**). | Câu nhiều đáp án: **giữ A**, dùng Quy tắc 1–3 loại 2 câu nhiễu là ra bộ đáp án đúng. Câu 1 đáp án: thuộc nhóm ngoại lệ ở Mục 4, còn lại đa số là **A**. |
| **SWE201c** | Chữ cái **rải đều A, B, C, D, E** (trong đó **B, C** rất nhiều). | Có thể **không chứa A**; bám sát đúng định nghĩa kỹ thuật. | **TUYỆT ĐỐI KHÔNG dùng mẹo "chọn A"** cho SWE201c! Phải bắt đúng cặp từ khóa chuyên ngành và chữ **NOT/FALSE**. |

---

## 3. Bảng bắt từ khóa "Nhìn là chọn" (Chung cho cả 2 môn)

### 3.1 Quy trình, Mô hình phát triển, Agile / Scrum / Lean / XP

| Thấy từ khóa này trong câu hỏi | Chọn đáp án chứa ý này |
| :--- | :--- |
| Lợi ích chính của **Agile** / khi nhu cầu đổi liên tục | **Adapt to change / Manage changing priorities** |
| **Retrospective** meeting | **Reflect on past iterations and improve** |
| **Product Owner** vs **Scrum Master** | PO = **prioritizes Product Backlog**; SM = điều phối quy trình Scrum |
| **Daily Scrum** / **Sprint Planning** | Daily Scrum = **15-min sync**; Sprint Planning = **Capacity determination** |
| **Burndown Chart** vs **Velocity** | Burndown = **Remaining work vs time**; Velocity = **Work completed in a sprint** |
| **Agile** với tài liệu & phát hành | Viết tài liệu **when it provides value**; giao bản chạy được ra **some environment** để lấy feedback |
| **Planning Poker** / **Spike story** / **Pair Programming** | Đồng thuận ước lượng = **Planning Poker**; không ước lượng được = **Spike story**; 2 người 1 máy = **Pair Programming** |
| **Kanban** vs **WIP** | Giao nhanh giữ chất lượng = **Minimize WIP**; *Daily stand-up* **KHÔNG** thuộc cốt lõi Kanban |
| **Lean** / **Lean Startup** | Lean = **Reduce useless activity** / **Defer commitment (enough info)** / **Establish Pull (actual demand)**; Startup = **Build -> Measure -> Learn**, **MVP**, **Innovation accounting** |
| **Waterfall** / **V-Model** / **Sashimi** / **Incremental** / **Spiral** / **UP** | Waterfall mạnh ở **Documentation each phase** (tệ cho startup ý tưởng mới); V-Model = **parallel dev & testing** (nhánh phải = **Test & validation**); Sashimi = **overlap design & coding**; Incremental = **thêm dần từng phần** (ra thị trường nhanh); Spiral bước 1 = **Determine objectives**; UP = **Iterative**, phức tạp (không hợp dự án rất nhỏ) |
| Bắt đầu từ tổng thể rồi chia nhỏ | **Top-down approach** |

### 3.2 Yêu cầu, Use Case & Sơ đồ UML

| Thấy từ khóa này trong câu hỏi | Chọn đáp án chứa ý này |
| :--- | :--- |
| Bước cốt lõi khi phân tích / xác thực yêu cầu | **Engaging with end users**, **Peer/Thorough reviews**, **Traceability**, **Feedback loops** |
| **User Requirement** vs **System Specification** | User req = **WHAT** hệ thống làm; System spec = **HOW / constraints** |
| **User Story** tốt vs lỗi `"easy to use"` | Mô tả ngắn từ **góc nhìn end-user**; 3 thành phần = **Card, Conversation, Confirmation** (KHÔNG có *Template*); `"easy to use"` = **Not testable** |
| **WRSPM** model | **World, Requirement, Specification, Program, Machine**; mục tiêu: **Specifications meet Requirements** |
| **Actor** / Gom Use Case / **Extension points** / **Pre-Postconditions** | Actor = **Use case diagram**; Gom UC = **Common goals**; Extension points = **Optional paths**; Pre/Post = **Initial state & expected outcomes** |
| Cấu trúc tĩnh (**Structure**) vs Hành vi động (**Dynamic**) | Structure = **Class Diagram**; Dynamic = **Sequence, Activity, State machine** |
| Chi tiết trong **Class Diagram** | **Generalization** = nét liền + tam giác rỗng; **Multiplicity** = số lượng (`One to many`); **Constraints** = điều kiện/quy tắc; **Binary vs Ternary** = số lớp tham gia |

### 3.3 Thiết kế hướng đối tượng, Cohesion, Coupling & Design Patterns

| Thấy từ khóa này trong câu hỏi | Chọn đáp án chứa ý này |
| :--- | :--- |
| **Cohesion** (gắn kết BÊN TRONG 1 module) | **Strong** = `Object, Functional`; **Medium** = `Communicational, Sequential`; **Chạy cùng lúc / Tệ nhất** = `Temporal` |
| **Coupling** (phụ thuộc GIỮA các module) | **Tight (chặt)** = `Content, Common (global data/var), External`; **Loose (lỏng)** = `Data, Message, None` (giao tiếp qua tham số/message = **Loose message**) |
| **Information Hiding** / **God Class** / **Control Class** | Giấu thuật toán = **Information Hiding**; Ôm nhiều việc, vi phạm SRP = **God Class**; Điều phối Boundary & Entity = **Control class** |
| **Observer** / **Factory** / **Strategy** | Thông báo khi đổi trạng thái = **Observer**; Tạo object linh hoạt, chuẩn **Open/Closed** = **Factory**; Đổi thuật toán tại runtime = **Strategy** |
| **Bridge** / **Proxy** / **Mediator** / **Singleton** / **Decorator** | Tách Abstraction & Implementation = **Bridge**; Đại diện kiểm soát truy cập (`placeholder`) = **Proxy**; Trung gian giao tiếp = **Mediator** |

### 3.4 Kiểm thử, Chất lượng mã nguồn, Quản lý cấu hình & Triển khai

| Thấy từ khóa này trong câu hỏi | Chọn đáp án chứa ý này |
| :--- | :--- |
| **Testing** vs **Debugging** | Testing = **identifies/finds errors**; Debugging = **fixes them** |
| Các loại kiểm thử chính | Không xem code = **Black box**; Xem logic nội bộ = **White box**; Từng thành phần lẻ = **Unit testing**; Đảm bảo code mới không hỏng tính năng cũ = **Regression**; Đáp ứng nghiệp vụ/người dùng = **Acceptance / Validation** |
| Kỹ thuật thiết kế Test Case | Giá trị rìa/min-max = **Boundary testing**; Chia vùng hợp lệ/không hợp lệ = **Equivalence partitioning**; Vòng lặp = **Entry/exit + Initialization**; Flow graph / Cyclomatic = **Basis path testing** |
| **Static analysis** / **Defensive programming** / **Refactoring** | Static analysis = **Unused variables, Duplicated code, Memory leaks**; Defensive = **Input validation, Error handling, Assertions**; Refactoring = **Extract Method, Rename Variable, Remove Duplicated Code** |
| **Version control** vs **Change mgmt** vs **Config mgmt** | Version control = **code history**; Change mgmt = **process**; Configuration mgmt = **consistency across environments** |
| **Cutover** & **Deployment** | Chuyển 2 môi trường = **Blue-Green**; Máy chạy sẵn, đồng bộ = **Warm standby**; Chưa cài, sẵn sàng setup từ đầu = **Cold backup** |

### 3.5 AI, Dữ liệu & Dự án (Thường gặp ở SWE202c)

| Thấy từ khóa này trong câu hỏi | Chọn đáp án chứa ý này |
| :--- | :--- |
| **Đạo đức AI** (Ethical & Compliance) | **Bias in algorithms, Privacy & data protection, Job displacement** (hoặc **Privacy, Transparency, Accountability**) |
| **GenAI** vs **Traditional AI** & Lợi thế coding | GenAI = **tạo nội dung mới**; Traditional = **pattern recognition**; Coding = **tự động việc lặp, sinh unit test, gợi ý/refactor** (không thay thế dev) |
| **Movie shop** & **Decision Tree** | Hành vi khách hàng = **Customer segmentation**; Kho theo mùa = **Just-In-Time (JIT)**; Decision tree = **Nodes, Edges, Leaves** |
| **Estimation** & **Risk** & **Plan** | Giống dự án trước = **Analogous**; Mục tiêu ước lượng = **Predict size & duration**; Đánh giá tác động rủi ro = **Risk assessment workshop**; Lịch trình/mốc = **Schedule Management Plan** |

---

## 4. Danh sách nhanh các câu hay chọn nhầm chữ cái (Ngoại lệ SWE202c)

Với **SWE202c**, hầu hết câu 1 đáp án là **A**, nhưng hãy dè chừng **15 cụm từ khóa hay rơi vào B, C, D** dưới đây:

- **Chọn B:**
  - Phân tích hành vi khách hàng (movie shop) → **Customer segmentation**
  - Thách thức xã hội của GenAI → **Lack of transparency in decision-making**
  - Gom chức năng thành Use Case → **Identifying common goals**
  - Mục đích **Constraints** trong Class Diagram → **Specify conditions and rules**
  - Mục đích **Estimation techniques** → **Predict project size and duration**
  - Khái niệm **User story** → **Simple description from an end-user perspective**
  - Mẫu chọn thuật toán linh hoạt → **Strategy Pattern**
- **Chọn C:**
  - Xác định/mô tả **Actors** → **Use case diagram**
  - Ký hiệu **Generalization** (kế thừa) → **Solid line + hollow arrowhead**
  - Đánh giá rủi ro lên phạm vi dự án → **Running a risk assessment workshop**
  - Hệ thống phản hồi input và đổi trạng thái → **Use Case Scenario**
  - Vai trò **State machine diagram** (movie shop) → **Clear visualization of states and transitions**
  - Bắt đầu từ tổng thể rồi chia nhỏ → **Top-down approach**
- **Chọn D:**
  - Vai trò **Extension points** → **Optional paths / flexibility**
  - Mục đích **Preconditions & Postconditions** → **Initial state & expected outcomes**
  - Ý nghĩa của **Software Engineering** → **Framework for organizing, planning, executing projects efficiently**
