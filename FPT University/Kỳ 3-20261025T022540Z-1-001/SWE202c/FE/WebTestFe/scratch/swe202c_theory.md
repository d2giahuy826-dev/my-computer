# SWE202c – Tóm tắt lý thuyết

*Tổng hợp kiến thức từ 50 câu hỏi ôn tập (đề SU26 – RE), mở rộng theo chủ đề*

| Phần | Nội dung |
| :--- | :--- |
| 1 | Kỹ thuật phần mềm và vòng đời phát triển |
| 2 | Waterfall, Agile và Scrum |
| 3 | Quản lý dự án: kế hoạch, ước lượng, rủi ro |
| 4 | Phân tích và xác thực yêu cầu |
| 5 | Use case |
| 6 | Domain model và UML class diagram |
| 7 | Design pattern và nguyên lý thiết kế |
| 8 | Kiểm thử phần mềm |
| 9 | Chất lượng mã nguồn: refactoring, lập trình phòng thủ, metric |
| 10 | Quản lý cấu hình, version control, CI |
| 11 | Dữ liệu và phân tích (bối cảnh cửa hàng phim) |
| 12 | Generative AI và đạo đức AI |
| 13 | Mẹo làm bài và bảng tra nhanh |

> **Ghi chú:** Phần "Liên hệ đề thi" trỏ về số câu trong file đáp án đã đưa. Nội dung mở rộng ngoài đề là kiến thức nền tổng quát để hiểu sâu hơn, bạn nên đối chiếu với giáo trình môn học.

---

## 1. Kỹ thuật phần mềm và vòng đời phát triển

### 1.1 Kỹ thuật phần mềm là gì

Kỹ thuật phần mềm (Software Engineering) là việc áp dụng cách tiếp cận có hệ thống, có kỷ luật và đo lường được vào phát triển, vận hành và bảo trì phần mềm. Giá trị cốt lõi là cung cấp **khung để tổ chức, lập kế hoạch và thực hiện dự án hiệu quả**. Nó không chỉ là lập trình, không loại bỏ hết rủi ro và không bảo đảm dự án thành công.

**Mục đích của phân tích và thiết kế hệ thống:** tạo ra hệ thống hiệu quả và đáp ứng đúng nhu cầu người dùng, chứ không phải dùng công nghệ mới nhất hay làm hệ thống phức tạp hơn.

### 1.2 Các giai đoạn của vòng đời (SDLC)

| Giai đoạn | Câu hỏi trọng tâm | Sản phẩm đầu ra |
| :--- | :--- | :--- |
| Thu thập và phân tích yêu cầu | Hệ thống cần làm gì cho ai? | Tài liệu yêu cầu, use case, user story |
| Thiết kế | Hệ thống được cấu trúc ra sao? | Class diagram, kiến trúc, database schema |
| Cài đặt | Viết mã như thế nào? | Mã nguồn, unit test |
| Kiểm thử | Đúng và đủ chưa? | Test case, báo cáo lỗi |
| Triển khai và bảo trì | Vận hành và cải tiến ra sao? | Bản phát hành, bản vá |

### 1.3 Các yếu tố ảnh hưởng chất lượng quy trình và con người

Hai yếu tố chính là **giao tiếp hiệu quả trong nhóm** và **đào tạo, phát triển liên tục**. Marketing, thương hiệu hay nâng cấp phần cứng không phải yếu tố chính của chất lượng quy trình.

### 1.4 Phân biệt các giai đoạn dễ nhầm

- Thiết kế database schema, viết unit test thuộc **thiết kế/cài đặt**, không phải phân tích yêu cầu.
- Lập trình và triển khai ngay là các bước **sau** khi đã hiểu và xác nhận yêu cầu.

> **Liên hệ đề thi**
> Câu 17, 40, 48, 25, 37.

---

## 2. Waterfall, Agile và Scrum

### 2.1 Agile

Agile là cách tiếp cận lặp và tăng dần: chia công việc thành các vòng lặp ngắn, giao sản phẩm chạy được sớm, lấy phản hồi và điều chỉnh. Lợi ích chính là **khả năng thích ứng với thay đổi**. Agile **không** đảm bảo giao hàng đúng hạn, và cũng không có nghĩa là bỏ hết tài liệu hay chốt toàn bộ yêu cầu từ đầu.

Bốn giá trị của Tuyên ngôn Agile (2001): cá nhân và tương tác hơn quy trình và công cụ; phần mềm chạy được hơn tài liệu đầy đủ; hợp tác với khách hàng hơn đàm phán hợp đồng; phản hồi thay đổi hơn bám theo kế hoạch.

### 2.2 Waterfall (mô hình thác nước) và so sánh với Agile

Waterfall là mô hình **tuần tự**: các giai đoạn yêu cầu, thiết kế, cài đặt, kiểm thử, triển khai và bảo trì nối tiếp nhau, giai đoạn trước hoàn tất (và được duyệt) thì mới sang giai đoạn sau. Yêu cầu được chốt gần như toàn bộ ngay từ đầu, tài liệu chi tiết, khách hàng chủ yếu tham gia ở đầu và cuối dự án. Biến thể phổ biến là **V-model**, gắn mỗi giai đoạn phát triển với một mức kiểm thử tương ứng.

- **Ưu điểm:** cấu trúc rõ ràng, dễ lập kế hoạch và ước lượng ngân sách, tài liệu đầy đủ, dễ kiểm soát tiến độ; phù hợp dự án yêu cầu ổn định, ràng buộc pháp lý hoặc an toàn chặt chẽ.
- **Nhược điểm:** khó thay đổi yêu cầu giữa chừng và tốn kém; lỗi hoặc hiểu sai yêu cầu bị phát hiện muộn; khách hàng chỉ thấy sản phẩm ở cuối; rủi ro dồn về giai đoạn kiểm thử.

| Tiêu chí | Waterfall | Agile |
| :--- | :--- | :--- |
| Cách tiến hành | Tuần tự theo giai đoạn | Lặp ngắn (sprint), giao dần |
| Yêu cầu | Chốt sớm, ít đổi | Chào đón thay đổi |
| Phản hồi khách hàng | Chủ yếu ở cuối | Liên tục sau mỗi vòng lặp |
| Tài liệu | Nhiều, chi tiết | Vừa đủ, ưu tiên phần mềm chạy được |
| Phát hiện lỗi | Muộn | Sớm |
| Phù hợp với | Yêu cầu rõ, ổn định, ràng buộc chặt | Yêu cầu chưa rõ, hay thay đổi |

> **Liên hệ đề thi**
> Không có câu nào hỏi riêng về Waterfall, nhưng Câu 4 (lợi ích của Agile) chính là sự đối lập với Waterfall: Agile thích ứng thay đổi, còn "detailed upfront requirements" và "increased documentation" là đặc trưng của cách làm kiểu Waterfall nên bị loại.

### 2.3 Scrum

| Thành phần | Nội dung |
| :--- | :--- |
| Vai trò (3) | **Product Owner:** quản lý và sắp xếp ưu tiên Product Backlog, đại diện nhu cầu khách hàng.<br>**Scrum Master:** giúp nhóm áp dụng Scrum, gỡ trở ngại.<br>**Development Team:** tự tổ chức, tạo ra bản tăng trưởng sản phẩm. |
| Sự kiện | Sprint; Sprint Planning (lập kế hoạch và giao việc cho sprint); Daily Scrum (họp ngắn hằng ngày); Sprint Review (trình bày kết quả); **Retrospective** (nhìn lại để cải tiến quy trình). |
| Artifact | Product Backlog; Sprint Backlog; Increment. |

> **Bẫy thường gặp**
> Project Coordinator và Quality Assurance Manager **không** phải vai trò chính thức của Scrum. Retrospective không dùng để giao việc (đó là Sprint Planning), không đánh giá cá nhân, và không chốt user story (việc của backlog refinement).

### 2.4 Kanban và XP (kiến thức mở rộng)

- **Kanban:** bảng trực quan các cột trạng thái, giới hạn số việc đang làm (WIP limit), không bắt buộc sprint.
- **XP:** nhấn mạnh thực hành kỹ thuật như lập trình cặp, TDD, tích hợp liên tục, refactoring.

> **Liên hệ đề thi**
> Câu 4, 23, 49.

---

## 3. Quản lý dự án: kế hoạch, ước lượng, rủi ro

### 3.1 Vai trò project manager

Trách nhiệm chính là **điều phối công việc và hoạt động giữa các thành viên**. Viết mã, kiểm thử, thiết kế giao diện là việc của các vai trò chuyên môn.

### 3.2 Kế hoạch dự án

Xác định các thành phần chính của kế hoạch (phạm vi, công việc, lịch, nguồn lực, rủi ro, chất lượng, giao tiếp) nhằm tạo **khung có cấu trúc cho việc lập lịch và phân bổ nguồn lực**. Kế hoạch không thể loại bỏ mọi rủi ro, không tự bảo đảm đúng ngân sách và không tự động hóa công việc.

### 3.3 Các kỹ thuật ước lượng

| Kỹ thuật | Cách làm | Khi dùng |
| :--- | :--- | :--- |
| **Analogous (tương tự)** | Dựa trên các dự án tương tự đã làm để suy ra quy mô và thời gian | Giai đoạn đầu, ít thông tin |
| Bottom-up | Ước lượng từng công việc nhỏ rồi cộng dồn | Đã có WBS chi tiết, độ chính xác cao |
| Top-down | Ước lượng tổng thể rồi chia xuống các phần | Cần con số nhanh |
| Parametric | Dùng mô hình thống kê/công thức (ví dụ COCOMO) từ các tham số như số dòng mã | Có dữ liệu lịch sử đáng tin |
| Three-point (PERT) | E = (O + 4M + P) / 6, với O lạc quan, M khả dĩ nhất, P bi quan | Giảm bất định |

### 3.4 Đánh giá rủi ro

Mục tiêu chính của đánh giá rủi ro là **đánh giá khả năng xảy ra (likelihood) và mức độ tác động (impact)** của các rủi ro tiềm ẩn để ưu tiên xử lý. Không thể loại bỏ mọi rủi ro; mục tiêu cũng không phải quy trách nhiệm hay cắt giảm chi phí.

Các chiến lược ứng phó thường gặp: tránh (avoid), giảm thiểu (mitigate), chuyển giao (transfer), chấp nhận (accept).

> **Liên hệ đề thi**
> Câu 11, 13, 19, 35.

---

## 4. Phân tích và xác thực yêu cầu

### 4.1 Hoạt động trong phân tích yêu cầu

- Phỏng vấn stakeholder, phân tích nhu cầu stakeholder.
- Rà soát nội dung tài liệu yêu cầu và kiểm tra tính nhất quán của yêu cầu.
- Vẽ use case diagram, viết user story chi tiết.

### 4.2 Xác thực (validation) yêu cầu hiệu quả

- Review thường xuyên với stakeholder; tổ chức workshop xác thực yêu cầu.
- Đảm bảo yêu cầu rõ ràng, không mơ hồ.
- Kiểm tra tính đầy đủ và nhất quán bằng **peer review, phân tích truy vết (traceability)** và công cụ tự động.
- Sai lầm: chỉ ghi tài liệu mà không review, chỉ dựa vào phỏng vấn ban đầu, bỏ qua phản hồi stakeholder.

### 4.3 Requirements Worksheet

Giúp tổ chức và ghi nhận yêu cầu một cách hệ thống, theo dõi thay đổi yêu cầu theo thời gian và hỗ trợ giao tiếp trong nhóm. Nó **không** thay thế tài liệu đặc tả kỹ thuật và **không** loại bỏ việc trao đổi với stakeholder.

### 4.4 Truy vết yêu cầu (traceability)

Là việc liên kết hai chiều giữa yêu cầu, thiết kế, mã nguồn và test case. Nhờ đó biết mỗi yêu cầu đã được cài đặt và kiểm thử chưa, và khi yêu cầu đổi thì phần nào bị ảnh hưởng.

### 4.5 Mục tiêu thiết kế chất lượng

Yếu tố then chốt để mục tiêu phù hợp và khả thi là **yêu cầu của stakeholder**. Xu hướng thị trường, sở thích nhóm, deadline chỉ mang tính tham khảo.

> **Liên hệ đề thi**
> Câu 3, 7, 22, 25, 37, 46.

---

## 5. Use case

Use case mô tả cách một tác nhân (actor) tương tác với hệ thống để đạt một mục tiêu. Use case diagram cho cái nhìn tổng quan; phần đặc tả văn bản mới chứa chi tiết.

### 5.1 Các thành phần của một đặc tả use case

| Thành phần | Ý nghĩa |
| :--- | :--- |
| Precondition | Trạng thái hệ thống phải đúng **trước** khi use case bắt đầu |
| Postcondition | Kết quả/trạng thái mong đợi **sau** khi use case kết thúc |
| Main flow | Luồng thành công chính |
| Alternative flow | Các luồng thay thế khi điều kiện khác đi |
| Exception/Error flow | Xử lý lỗi |
| Extension point | Điểm trong use case nơi có thể mở rộng thêm hành vi tùy chọn (quan hệ `<<extend>>`) |

### 5.2 Quan hệ giữa các use case

- **include:** use case gốc luôn gọi use case được include (tái sử dụng hành vi bắt buộc).
- **extend:** use case mở rộng chỉ chạy khi thỏa điều kiện, gắn vào extension point.

### 5.3 Trừu tượng hóa (abstraction)

Trong phân tích use case, abstraction giúp **đơn giản hóa hệ thống phức tạp bằng cách tập trung vào các thao tác mức cao**, chưa sa vào chi tiết cài đặt. Nó không xóa hết độ phức tạp và không làm tăng độ phức tạp.

> **Liên hệ đề thi**
> Câu 8, 32, 38, 47. Câu 8 (cửa hàng phim) nhấn mạnh: xác định yêu cầu người dùng, vẽ use case chi tiết, kiểm thử và xác nhận hệ thống.

---

## 6. Domain model và UML class diagram

### 6.1 Xây dựng domain model

Gồm ba việc: **xác định thực thể chính**, thiết lập quan hệ giữa các thực thể và định nghĩa thuộc tính cho mỗi thực thể. Domain model không tập trung vào giao diện và không được bỏ qua quy tắc nghiệp vụ.

### 6.2 Quản lý thuộc tính trong class diagram

Thuộc tính cần **phù hợp với mục đích của lớp**, có kiểu dữ liệu thích hợp và **nhất quán với domain model**. Thứ tự chữ cái và độ dài tên không phải tiêu chí quan trọng.

### 6.3 Chọn loại sơ đồ UML

| Sơ đồ | Mô tả | Loại |
| :--- | :--- | :--- |
| **Class diagram** | Các lớp và quan hệ giữa chúng (ví dụ chủ tài khoản, tài khoản, giao dịch) | Cấu trúc tĩnh |
| Sequence diagram | Thứ tự thông điệp giữa các đối tượng theo thời gian | Hành vi |
| Activity diagram | Luồng hoạt động, quy trình | Hành vi |
| State diagram | Các trạng thái của một đối tượng và chuyển trạng thái | Hành vi |

### 6.4 Ký hiệu quan hệ trong class diagram

| Quan hệ | Ký hiệu |
| :--- | :--- |
| Association | Đường nét liền |
| **Generalization (kế thừa)** | Đường nét liền, đầu mũi tên là **tam giác rỗng** hướng về lớp cha |
| Aggregation | Đường nét liền, hình thoi **rỗng** ở phía toàn thể |
| Composition | Đường nét liền, hình thoi **đặc** ở phía toàn thể |
| Dependency | Đường nét đứt, mũi tên mở |
| Realization (cài đặt interface) | Đường nét đứt, tam giác rỗng |

### 6.5 Multiplicity (bội số)

Multiplicity cho biết số đối tượng tham gia một quan hệ, ví dụ **1, 0..1, 0..\*, 1..\***. "One to many" là một ví dụ. Cần phân biệt: *Private* là mức truy cập, *Abstract* là đặc tính của lớp, *extends* là kế thừa.

> **Liên hệ đề thi**
> Câu 1, 6, 12, 24, 27.

---

## 7. Design pattern và nguyên lý thiết kế

Design pattern là lời giải đã được kiểm chứng cho các vấn đề thiết kế lặp lại. Chia thành ba nhóm: khởi tạo (creational), cấu trúc (structural) và hành vi (behavioral).

### 7.1 Các pattern xuất hiện trong đề

| Pattern | Nhóm | Ý chính |
| :--- | :--- | :--- |
| **Singleton** | Creational | Chỉ có một thể hiện của lớp và có điểm truy cập toàn cục |
| **Factory** | Creational | Tạo đối tượng mà không chỉ định lớp cụ thể; hỗ trợ nguyên lý Open-Closed (thêm loại mới không phải sửa code phía dùng) |
| **Strategy** | Behavioral | Đóng gói các thuật toán thành lớp hoán đổi được; hợp khi có nhiều cách cài đặt cho cùng việc |
| **Observer** | Behavioral | Đối tượng được thông báo khi đối tượng khác thay đổi; đăng ký/hủy đăng ký động; liên kết lỏng; dùng cho hệ thống sự kiện phân tán, không chỉ GUI |
| **Mediator** | Behavioral | Tập trung hóa giao tiếp giữa các thành phần qua đối tượng trung gian, giảm phụ thuộc trực tiếp |
| **Decorator** | Structural | Thêm chức năng cho đối tượng một cách linh hoạt mà không sửa lớp gốc |
| **Bridge** | Structural | Tách giao diện (abstraction) khỏi cài đặt (implementation) |

### 7.2 Nguyên lý Open-Closed

Thực thể phần mềm nên **mở cho mở rộng nhưng đóng với sửa đổi**. Thay vì sửa mã đang chạy tốt, ta thêm lớp mới. Đây là chữ O trong SOLID (Single responsibility, Open-closed, Liskov substitution, Interface segregation, Dependency inversion).

> **Mẹo nhớ**
> Khi đề mô tả: "một instance" → Singleton; "hoán đổi thuật toán" → Strategy; "thông báo khi thay đổi" → Observer; "trung gian giao tiếp" → Mediator; "tạo đối tượng không nêu lớp cụ thể" → Factory; "thêm chức năng động" → Decorator; "tách interface và implementation" → Bridge.

> **Liên hệ đề thi**
> Câu 10, 14, 26, 39. Lưu ý Câu 10: Observer hướng tới liên kết **lỏng**, nên ý "phải liên kết chặt" là sai.

---

## 8. Kiểm thử phần mềm

### 8.1 Mục đích và phân biệt khái niệm

- **Testing** phát hiện lỗi; **debugging** tìm nguyên nhân và sửa lỗi. Testing diễn ra trước debugging.
- Mục đích chính của kiểm thử là phát hiện lỗi để sửa, không phải tăng ngân sách hay kéo dài tiến độ.
- **Verification:** "Ta có xây sản phẩm đúng cách không?" (so với đặc tả). **Validation:** "Ta có xây đúng sản phẩm không?" (so với nhu cầu người dùng).

### 8.2 Các mức kiểm thử

- **Unit:** từng hàm/lớp.
- **Integration:** sự phối hợp giữa các module.
- **System:** toàn hệ thống.
- **Acceptance:** nguyên tắc quan trọng nhất là **phù hợp với kỳ vọng người dùng**, chứ không phải độ phủ mã hay tốc độ chạy test.

### 8.3 Kỹ thuật thiết kế test case

| Kỹ thuật | Loại | Ý chính |
| :--- | :--- | :--- |
| **Equivalence partitioning** | Black-box | Chia đầu vào thành các phân vùng hợp lệ và không hợp lệ; mỗi phân vùng chọn đại diện; giảm số test case mà vẫn giữ độ phủ |
| **Boundary testing** | Black-box | Kiểm thử ở **rìa miền giá trị** (nhỏ nhất, lớn nhất, ngay trong và ngay ngoài biên) vì lỗi hay xuất hiện ở đó |
| **Basis path testing (flow graph)** | White-box | Yếu tố then chốt là **số đường đi độc lập** = độ phức tạp cyclomatic V(G) = E − N + 2 (E: số cạnh, N: số nút) |

**Ví dụ boundary:** trường tuổi hợp lệ từ 18 đến 60. Phân vùng: dưới 18 (không hợp lệ), 18 đến 60 (hợp lệ), trên 60 (không hợp lệ). Giá trị biên nên thử: 17, 18, 19, 59, 60, 61.

Kiểm thử tải và thiết kế giao diện không thuộc kỹ thuật equivalence partitioning. Giao diện, màu sắc, cấu hình mạng không liên quan tới việc chọn test case từ flow graph.

> **Liên hệ đề thi**
> Câu 2, 9, 20, 30, 34, 36, 44.

---

## 9. Chất lượng mã nguồn

### 9.1 Refactoring

Cải thiện cấu trúc bên trong của mã mà **không đổi hành vi bên ngoài**. Các kỹ thuật phổ biến: **Extract Method, Rename Variable, Remove Duplicated Code**. Tăng độ sâu thụt lề hay làm rối mã (obfuscate) làm mã khó đọc hơn, ngược mục đích.

### 9.2 Lập trình phòng thủ (defensive programming)

Giả định rằng đầu vào và môi trường có thể sai, nên mã tự bảo vệ: **kiểm tra dữ liệu đầu vào (input validation), xử lý lỗi (error handling), dùng assertion**. Làm rối mã và tối ưu thời gian chạy không phải chiến lược phòng thủ.

### 9.3 Các thước đo chất lượng phần mềm

| Metric | Ý nghĩa |
| :--- | :--- |
| **Defect density** | Số lỗi trên đơn vị kích thước mã (thường trên KLOC) |
| **Code churn** | Tỷ lệ mã bị thêm/sửa/xóa theo thời gian; churn cao có thể báo hiệu bất ổn |
| **Mean time to failure** | Thời gian trung bình giữa các lần hỏng, đo độ tin cậy |
| Không phải metric chất lượng | Tăng thị phần, chỉ số hài lòng nhân viên (là chỉ số kinh doanh/nhân sự) |

### 9.4 Thực hành quản lý hệ thống lớn

**Tính mô-đun (modularity), quản lý phiên bản, tích hợp liên tục.** Bỏ qua tài liệu thiết kế hay kiểm thử tùy tiện làm hệ thống khó kiểm soát.

### 9.5 Cân nhắc khi triển khai thực tế

Cần đảm bảo **khả năng mở rộng (scalability)** để chịu tải tăng. Chỉ chú trọng thẩm mỹ mã, tránh mọi thư viện bên thứ ba, hoặc rút ngắn thời gian bằng mọi giá đều là cách làm sai.

> **Liên hệ đề thi**
> Câu 21, 28, 31, 33, 50.

---

## 10. Quản lý cấu hình, version control, CI

**Configuration management:** lợi ích chính là **đảm bảo tính nhất quán giữa các môi trường** (dev, test, production) và kiểm soát phiên bản cấu hình.

**Version control** (ví dụ Git): **quản lý các thay đổi của mã nguồn theo thời gian**, gồm lịch sử, nhánh (branch), gộp (merge), khôi phục và làm việc nhóm. Nó không giảm số lập trình viên cần thiết và không thay thế tài liệu hay kế hoạch.

**Continuous integration (CI):** lập trình viên tích hợp mã vào nhánh chung thường xuyên; mỗi lần tích hợp tự động build và chạy test để phát hiện lỗi tích hợp sớm.

| Công cụ | Giải quyết vấn đề |
| :--- | :--- |
| Configuration management | Môi trường nhất quán, cấu hình có phiên bản |
| Version control | Lịch sử thay đổi mã, cộng tác |
| CI | Tích hợp và kiểm tra tự động liên tục |

> **Liên hệ đề thi**
> Câu 5, 15, 28.

---

## 11. Dữ liệu và phân tích (bối cảnh cửa hàng phim)

### 11.1 Phương pháp phân tích

Để hiểu hành vi và sở thích khách hàng, phù hợp nhất là **phân tích phân khúc khách hàng (customer segmentation)**: chia khách thành nhóm theo hành vi, thể loại phim yêu thích, tần suất thuê/mua.

- Inventory turnover analysis: phân tích vòng quay kho hàng.
- SWOT: phân tích chiến lược (điểm mạnh, yếu, cơ hội, thách thức).
- Regression: kỹ thuật thống kê chung để mô hình hóa quan hệ giữa các biến.

### 11.2 Quản lý dữ liệu giao dịch hằng ngày

Ba khái niệm áp dụng trực tiếp: **chuẩn hóa cơ sở dữ liệu** (giảm dư thừa, tránh bất thường khi cập nhật), **toàn vẹn dữ liệu** (khóa chính/khóa ngoại, ràng buộc) và **bảo mật dữ liệu** (phân quyền, mã hóa).

Data mining và data warehousing thiên về phân tích dữ liệu lớn phục vụ ra quyết định, không phải quản lý dữ liệu giao dịch hằng ngày.

> **Liên hệ đề thi**
> Câu 16, 42. Hai câu này có thể thay đổi tùy cách hiểu đề, hãy đối chiếu giáo trình.

---

## 12. Generative AI và đạo đức AI

### 12.1 Ứng dụng của generative AI trong lập trình

- Tự động hóa tác vụ lập trình lặp lại (lợi thế chính).
- Sinh mã từ user story.
- Tối ưu mã hiện có.
- Không thay thế hoàn toàn lập trình viên, không loại bỏ nhu cầu debug, không đảm bảo chính xác 100%, không thay thế sáng tạo của con người, và không tạo ra linh kiện phần cứng.

### 12.2 Vấn đề đạo đức khi triển khai AI

- **Thiên kiến (bias)** trong thuật toán.
- **Quyền riêng tư và bảo vệ dữ liệu.**
- **Mất việc làm, tác động kinh tế.**
- Những thứ như "AI không tính toán phức tạp được" hay "màu giao diện AI" không phải vấn đề đạo đức.

### 12.3 Thành phần của tuân thủ đạo đức và quy định

| Thành phần | Giải thích |
| :--- | :--- |
| Bảo vệ quyền riêng tư dữ liệu | Thu thập, lưu trữ và dùng dữ liệu hợp pháp, có kiểm soát |
| Minh bạch | Rõ ràng về cách xử lý dữ liệu và dùng thuật toán |
| Trách nhiệm giải trình | Có người/tổ chức chịu trách nhiệm cho quyết định do AI đưa ra |
| Sai hướng | Tối đa hóa tự động hóa mà không giám sát con người; chỉ chạy theo lợi nhuận |

> **Liên hệ đề thi**
> Câu 18, 29, 41, 43, 45.

---

## 13. Mẹo làm bài và bảng tra nhanh

### 13.1 Quy luật nhận diện đáp án trong đề này

- Đáp án đúng thường là phương án **trung tính, mang tính nguyên tắc** ("cung cấp khung", "đảm bảo nhất quán", "phù hợp kỳ vọng người dùng").
- Phương án sai thường chứa từ tuyệt đối: "loại bỏ mọi rủi ro", "đảm bảo thành công", "hoàn toàn thay thế", "chỉ tập trung vào", "bỏ qua phản hồi".
- Câu "Select three correct answers" hoặc "Identify..." có nhiều đáp án: loại các lựa chọn mang nghĩa tiêu cực (ignore, only, obfuscate, ad-hoc) trước.
- Phân biệt chính xác nhóm khái niệm gần nhau: Scrum role vs vai trò chung; Strategy vs Decorator vs Observer; testing vs debugging; verification vs validation.

### 13.2 Bảng tra nhanh khái niệm – từ khóa

| Từ khóa trong đề | Khái niệm |
| :--- | :--- |
| Rìa miền giá trị đầu vào | Boundary testing |
| Số đường đi độc lập | Basis path / cyclomatic complexity |
| Phân vùng hợp lệ và không hợp lệ | Equivalence partitioning |
| Nhìn lại vòng lặp để cải tiến | Retrospective |
| Dựa trên dự án tương tự trước | Analogous estimation |
| Khả năng xảy ra và tác động | Đánh giá rủi ro |
| Tam giác rỗng, nét liền | Generalization |
| Trạng thái ban đầu và kết quả mong đợi | Precondition / Postcondition |
| Nhánh tùy chọn trong use case | Extension point |
| Môi trường nhất quán | Configuration management |
| Lịch sử thay đổi mã nguồn | Version control |
| Phân nhóm khách hàng theo hành vi | Customer segmentation |
| Bias, privacy, job displacement | Đạo đức AI |

> **Lưu ý về độ chính xác**
> Nội dung tổng hợp dựa trên file đáp án bạn cung cấp, trong đó có ghi chú rằng các câu 1, 8, 33, 36, 42 có thể khác nhau tùy cách hiểu đề. Với những câu đó, hãy ưu tiên giáo trình hoặc hướng dẫn của giảng viên.
