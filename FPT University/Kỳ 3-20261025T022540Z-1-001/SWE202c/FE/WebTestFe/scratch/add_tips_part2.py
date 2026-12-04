import json
import pathlib

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")

sp26_fe_existing = json.loads((base / "notes_152_201_explain.json").read_text(encoding="utf-8"))
swe201_re_existing = json.loads((base / "notes_202_251_explain.json").read_text(encoding="utf-8"))
swe201_fe_existing = json.loads((base / "notes_252_301_explain.json").read_text(encoding="utf-8"))

# 50 mẹo cho SWE202c - SP26 - FE (Slides 152..201)
tips_sp26_fe = [
    "Thấy 'project success (use case development)' -> bắt cụm 'Clear and detailed specifications all stakeholders understand' (A).",
    "Thấy 'validate requirements are complete' -> bước cốt lõi là 'Conducting a thorough requirements review' (A).",
    "Thấy 'Ethical considerations when deploying AI' -> nhớ bộ ba đạo đức kinh điển: Bias + Privacy + Job displacement (A, B, D).",
    "Thấy 'how modularity helps manage complexity' -> bắt cụm 'Breaking systems into smaller, manageable components' (A).",
    "Thấy 'outlining timeline and milestones' -> thấy timeline/milestones là chọn ngay 'Schedule Management Plan' (A).",
    "Thấy 'Factory Pattern in open-closed principle' -> bắt khẩu quyết 'Open for extension, closed for modification' (A); trùng SU26-RE Q14.",
    "Thấy 'important aspects of QA process' -> chọn 2 hoạt động đảm bảo tuân thủ & năng lực: Regular audits + Training programs (A, B).",
    "Thấy 'UML diagram for banking application structure' -> hỏi structure (cấu trúc) = Class Diagram (A); trùng SU26-RE Q12.",
    "Thấy 'commonly recognized design patterns' -> chọn 3 mẫu GoF kinh điển: Singleton + Factory + Decorator (A, B, C).",
    "Thấy 'identifying independent paths in a flow graph' -> thấy flow graph / independent paths = Basis path testing (A); trùng SU26-FE Q49.",
    "Thấy 'objective of black box testing' -> bắt cụm 'without examining internal code' (A).",
    "Thấy 'acceptance testing (movie shop)' -> bắt cụm 'meets business requirements' (A).",
    "[NGOẠI LỆ chọn B] Thấy 'purpose of estimation techniques' -> chọn B ('Predict project size and duration'); đừng nhầm sang A!",
    "Thấy 'retrospective meeting in Agile' -> bắt cụm 'Reflect on past iterations and improve' (A).",
    "[NGOẠI LỆ chọn B] Thấy 'customer behavior (movie shop)' -> bắt ngay 'Customer segmentation analysis' = B; trùng SU26-RE Q16.",
    "[NGOẠI LỆ chọn B] Thấy 'concept of a user story' -> bắt cụm 'end-user perspective' = B.",
    "Thấy 'how standards and metrics contribute to QA' -> chọn cụm thực tế 'Provide benchmarks and measurements' (A).",
    "Thấy 'example of multiplicity in UML' -> bắt ví dụ tỷ lệ 'One to many' (A); trùng SU26-RE Q6.",
    "Thấy 'impact of a risk' -> chọn 'Potential consequences on project milestones' (A).",
    "Thấy 'actions in implementing software tests' -> chọn 3 ý chuẩn: Clear test objectives + Appropriate tools + Test reviews (A, B, D).",
    "[NGOẠI LỆ chọn C] Thấy 'starting with overall design then breaking down' -> tổng thể trước rồi chia nhỏ = Top-down approach (C).",
    "Thấy 'true statements about Strategy Pattern' -> chọn đủ 3 đặc trưng Strategy: chọn ở runtime + đóng gói hành vi + độc lập client (A, B, D).",
    "Thấy 'elements of a UML Class Diagram' -> nhớ 3 phần tử cốt lõi của lớp & sơ đồ lớp: Attributes + Methods + Relationships (A, B, E).",
    "Thấy 'purpose of configuration management' -> bắt cụm 'Maintain consistency' (A); trùng SU26-RE Q5.",
    "Thấy 'AI enhances Java workflows - 3' -> chọn 3 tính năng coding AI: Refactoring + Unit tests + Code suggestions (A, B, D).",
    "Thấy 'conditions causing extension in a use case - 3' -> nhớ 3 loại kích hoạt extend: Condition-based + Event-driven + Exception-driven (A, B, C).",
    "Thấy 'advantage of incremental development' -> bắt cụm 'Frequent feedback and adjustments' (A).",
    "Thấy 'essential activity in requirements analysis' -> bắt cụm 'Engaging with end users' (A); trùng SU26-FE Q1.",
    "Thấy 'essential components of use-case model' -> chọn 3 thành phần: Actors + Scenarios + System boundaries (A, B, C).",
    "Thấy 'principles for designing system architectures' -> chọn bộ ba vàng kiến trúc: Modularity + Scalability + Maintainability (A, B, C).",
    "Thấy 'abstraction in use case analysis' -> bắt cụm 'Simplifying complex systems... essential features' (A).",
    "Thấy 'capturing system requirements' -> trọng tâm là 'Defining user interactions' (A).",
    "Thấy 'enhance chatbot with Amazon Q Developer' -> chọn 3 yếu tố công nghệ AI: Pre-trained models + Cloud-based + Continuous learning (A, B, D).",
    "Thấy 'metrics to measure software quality' -> chọn bộ ba chỉ số: Defect density + Code churn rate + Mean time to failure (A, C, E); trùng SU26-RE Q33.",
    "Thấy 'primary benefit of Factory Pattern' -> bắt cụm 'without specifying exact class' (A).",
    "Thấy 'critical consideration when applying implementation strategies' -> từ khóa vàng là 'scalability to handle increased load' (A); trùng SU26-RE Q21.",
    "Thấy 'evaluating effectiveness of test cases' -> chọn 3 tiêu chí đo được: Code coverage + Outcomes vs expected + Execution time/resource (A, B, D).",
    "Thấy 'state machine diagram (checkout)' -> chọn bộ ba chuẩn: States + Transitions + Initial State (A, B, C); trùng SU26-FE Q44.",
    "Thấy 'difference between testing and debugging' -> Testing = identifies errors; Debugging = fixes them (A); trùng SU26-RE Q30.",
    "Thấy 'actions when validating requirements' -> chọn bộ ba kiểm chứng: Peer reviews + Traceability + Automated tools (A, B, E); trùng SU26-RE Q22.",
    "Thấy 'purpose of defensive programming' -> bắt cụm 'unexpected inputs gracefully' (A).",
    "Thấy 'Amazon Q Developer assists Java documentation' -> bắt cụm 'Analyzing code semantics and auto-generating documentation' (A).",
    "Thấy 'components of a decision tree' -> chọn bộ ba cấu trúc cây: Nodes + Edges + Leaves (A, B, C); trùng SU26-FE Q23.",
    "Thấy 'recommended version control practices' -> chọn 3 thói quen tốt: Frequent commits + Feature branching + Code reviews (A, C, D).",
    "Thấy 'conditions to consider in loop testing' -> nhớ cặp cố định: Entry/exit + Initialization = A, C; trùng SU26-FE Q7.",
    "Thấy 'techniques applying requirements for project success' -> chọn 3 động từ quản lý: Prioritizing + Validating + Tracking changes (A, B, C).",
    "Thấy 'how UML diagrams aid system design' -> bắt cụm 'Visually representing components and relationships' (A).",
    "Thấy 'purpose of Scrum' -> bắt cụm 'Framework for managing work with iterative progress' (A); trùng SU26-FE Q4.",
    "Thấy 'hidden layer in neural network' -> tầng ẩn nằm giữa: nhận input, biến đổi (transformation) rồi chuyển sang output layer (A).",
    "Thấy 'Requirements Worksheet' + 'gathering requirements' -> chọn 3 yếu tố nền tảng: Stakeholder needs + Legal/regulatory + Feasibility (A, B, D)."
]

# 50 mẹo cho SWE201c - SU26 - RE (Slides 202..251) -- Lưu ý: KHÔNG dùng mẹo "chọn A" ở SWE201c!
tips_swe201_re = [
    "SWE201c (không ưu tiên A): Thấy 'ready for a full setup and install' -> máy nguội chưa cài sẵn = Cold backup (C). Phân biệt Warm = 'running and ready'.",
    "Thấy 'global data or global variable' -> biến dùng chung toàn cục = Tight common coupling (A).",
    "Thấy 'two types of strong cohesion' -> nhớ cặp Strong = Object & functional (C).",
    "Thấy 'effective elements of waterfall' -> điểm mạnh của Waterfall là 'Documentation in each phase' (A); đừng nhầm tốc độ hay đáp ứng tức thì.",
    "Thấy 'very complex set of concepts widely used across functionalities' -> kiến trúc phân tầng = Layered (B).",
    "[CÂU PHỦ ĐỊNH NOT] Thấy 'NOT benefits of Unified Process' -> UP phức tạp nên 'Easy to understand and implement' (C) là SAI -> chọn C.",
    "Thấy 'non-functional requirement for security' -> chọn câu chứa chuẩn kỹ thuật đo lường/mã hóa 'AES-256' (B); Reset password/Add user là chức năng.",
    "Thấy 'two types of medium cohesion' -> nhớ cặp Medium = Communicational & sequential (C).",
    "Thấy user story 'easy to use' -> tính từ mơ hồ không đo kiểm được = 'It is not testable' (B); lặp lại ở Q47.",
    "Thấy 'three types of tight coupling' -> nhớ bộ ba chặt: Content, Common, External (B).",
    "Thấy 'sort function provides no details' -> giấu thuật toán bên trong = Information Hiding (A).",
    "Thấy 'necessary before proper testing' -> trong SWE201c chọn phương án đủ cả 4 yếu tố: inputs + expected output + oracle + actual output (C).",
    "Thấy 'how well a module meets a single well-defined goal' -> nhắc tới 1 module làm tốt 1 việc = Cohesion (B); khác với Coupling giữa nhiều module.",
    "Thấy 'Lean helps increase productivity' -> triết lý Lean = loại bỏ lãng phí ('Reducing useless activity') = C; lặp lại ở Q48.",
    "Thấy 'Who prioritizes the work in Scrum?' -> xếp ưu tiên Product Backlog là việc của Product Owner (D).",
    "Thấy 'Lean Startup' + 'testing assumptions' -> Build tạo ra, Measure đo, Learn là bước rút kết luận kiểm chứng giả thuyết = C.",
    "[CÂU PHỦ ĐỊNH NOT] Thấy 'NOT key components of user stories' -> nhớ 3 C's (Card, Conversation, Confirmation) -> thừa 'Template' (B).",
    "Thấy 'well known, short on time, overlap design & coding' -> Waterfall gối đầu = Sashimi (A).",
    "Thấy 'key activity in sprint planning' -> phải tính sức chứa đội trước = Capacity determination (A).",
    "Thấy 'benefits of phase gates / stage gates' -> chọn 2 lợi ích kiểm soát: Improved risk management (A) + Enhanced project control (C).",
    "[CÂU PHỦ ĐỊNH FALSE] Thấy 'Select the false statement' (CI/Jenkins/Coverage) -> chọn B (CI có thể chặn/loại thay vì 'cannot remove').",
    "Thấy 'purpose of WRSPM model' -> nhớ chiều đúng: Specifications meet Requirements (A), không phải ngược lại.",
    "Thấy 'defer commitment' trong Lean -> trì hoãn quyết định tới khi có 'enough information from alternatives' (C), không phải đợi sát deadline.",
    "Thấy 'align with agile mindset' -> chọn tình huống B: ưu tiên đáp ứng nhu cầu người dùng thay vì cứng nhắc theo spec ban đầu.",
    "Thấy 'well-defined reqs, time-to-market critical' -> cần ra mắt từng phần nhanh khi yêu cầu đã rõ = Incremental (C).",
    "Thấy 'primary purpose of calculating velocity' -> Velocity = lượng việc hoàn thành trong 1 sprint (D), không dùng để đánh giá cá nhân.",
    "Thấy 'best describes incremental model' -> từ khóa 'adding functional parts until full system is completed' (C).",
    "Thấy 'Just enough, just in time' -> lập kế hoạch high-level cho release và chi tiết cho daily tasks (B).",
    "Thấy 'time to spend on the requirements stage' -> nhớ con số chuẩn của SWE201c = 10% (C).",
    "Thấy 'switching between two environments' -> chuyển 2 môi trường qua lại = Blue-Green Deployment (A).",
    "Thấy 'Burndown Chart show during a Sprint' -> Burndown đi xuống = 'remaining work versus time' (C).",
    "Thấy 'Establish Pull' trong Lean -> Pull = làm theo nhu cầu thực tế khách hàng ('actual customer demand') = A.",
    "[CÂU PHỦ ĐỊNH NOT] Thấy 'NOT a core property of Kanban' -> 'Daily stand-up' (A) là của Scrum, không nằm trong thuộc tính cốt lõi Kanban.",
    "Thấy có phương án 'All of the answers' (về Cohesion) -> trong SWE201c, 'All of the answers' là đáp án đúng (E).",
    "Thấy có phương án 'All of the answers' (subsystems vs modules) -> chọn ngay 'All of the answers' (C).",
    "Thấy 'reduce dev cycle time without compromising quality' -> chọn cả 3: Streamlining comm + Automation + Prioritization (A, B, C).",
    "Thấy '15-min sync' trong Scrum -> sự kiện 15 phút hằng ngày = Daily Scrum (C).",
    "Thấy 'Observer Pattern' + 'role of Subject' -> Subject là bên phát tín hiệu = 'notifies observers when state changes' (B).",
    "[CÂU PHỦ ĐỊNH NOT] Thấy 'NOT use unified process' -> dự án 'very small, simple' (B) không nên dùng UP vì quá nặng nề.",
    "Thấy 'Sprint Burndown Chart' -> chọn 'work remaining across time' (B); loại 'work accomplished' (đó là Burnup).",
    "Thấy 'Deliver working software frequently' -> Agile không ép lúc nào cũng lên production, miễn ra môi trường lấy feedback (B).",
    "Thấy 'loosest type of coupling' + 'parameters or message passing' -> nhớ cặp đối chiếu chữ trong đề = 'Loose message coupling' (C).",
    "Thấy 'how is Product Backlog arranged' -> sắp xếp theo độ ưu tiên: quan trọng nhất ở trên cùng, ít quan trọng ở dưới (C).",
    "Thấy 'distinguishes user requirement from system specification' -> User req = WHAT (làm gì), System spec = HOW/constraints (C).",
    "Thấy 'activated at the same time' -> cùng thời điểm (time) = Temporal cohesion (D).",
    "Thấy 'most appropriate for using Agile' -> chọn dự án có 'frequently changing customer needs' (B).",
    "Thấy user story 'easy to use' -> trùng Q9: mơ hồ không kiểm thử được = 'It is not testable' (B).",
    "Thấy 'Lean helps increase productivity' -> trùng Q14: giảm việc vô ích ('useless activity') = C.",
    "Thấy 'extent to which other modules must change when one module is modified' -> phụ thuộc giữa các module = Coupling (C).",
    "Thấy 'overall structure and fundamental organization' -> định nghĩa kinh điển của Architecture (C)."
]

# 50 mẹo cho SWE201c - SU26 - FE (Slides 252..301)
tips_swe201_fe = [
    "Thấy 'planning for deployment' -> chọn yếu tố thực thi cụ thể 'planned steps for installation' (C).",
    "Thấy 'XP team cannot estimate a story' -> không ước lượng được thì tách Spike story để nghiên cứu trước = D.",
    "Thấy 'throw-away prototyping vs exploratory' -> Throw-away dùng khi yêu cầu MƠ HỒ (poorly understood), Exploratory khi yêu cầu RÕ (well understood) = A.",
    "Thấy 'key activity in sprint planning' -> trùng RE Q19: Capacity determination (A).",
    "Thấy 'first step in each cycle of Spiral Model' -> bước 1 của Spiral luôn là Determine objectives (C).",
    "Thấy 'errors remain undiscovered if erroneous ___ never used' -> điền từ 'component' (A).",
    "Thấy 'deliver fast without compromising quality' -> mẹo Kanban/Lean = giới hạn việc dở dang 'Minimize WIP / items in-process' (D).",
    "Thấy 'static analysis can detect' -> chọn 3 lỗi phát hiện không cần chạy code: Unused variables + Duplicated code + Memory leaks (A, C, D).",
    "Thấy 'main improvement of V-Model vs Waterfall' -> V-Model nhấn mạnh chuẩn bị kiểm thử song song với phát triển ('parallel development and testing') = B.",
    "Thấy 'MVP' -> nhắc tới MVP là chọn ngay Lean Startup (C).",
    "Thấy 'primary purpose of Burndown chart' -> nhớ cặp Burndown = 'remaining work in a sprint' (B).",
    "Thấy 'right side of the V-model' -> chữ V: nhánh trái = thiết kế/đặc tả, nhánh phải = 'Project test & validation' (D).",
    "Thấy 'Product Backlog vs Sprint Backlog' -> Sprint Backlog được trích ra dựa trên Product Backlog (C).",
    "Thấy 'individual estimates then discuss to consensus' -> bỏ phiếu kín rồi thảo luận đồng thuận = Planning Poker (A).",
    "Thấy 'Whole Team' trong XP -> chọn cả 3 tinh thần tích cực (A, B, C): cùng cam kết, đủ kỹ năng, nhiệt huyết.",
    "Thấy 'Working software over comprehensive documentation' -> không phải bỏ tài liệu, mà là viết tài liệu 'when it provides value' (B).",
    "Thấy 'Elaboration phase (Unified Process)' -> theo key SWE201c FE chọn 'Requirements Gathering' (B).",
    "Thấy 'example of a non-functional requirement' -> tìm câu có con số đo hiệu năng 'within 2 seconds' (B).",
    "Thấy 'example of validation' -> Validation = làm đúng thứ user cần ('well-received by the user') = A.",
    "Thấy 'relative sizing over absolute sizing' -> tương đối dễ so sánh hơn tuyệt đối nên 'improves estimation accuracy' (A).",
    "Thấy 'Cohesion describes...' -> gắn kết BÊN TRONG 1 module ('within a module fits together') = A; trùng Q50.",
    "Thấy 'purpose of WRSPM model' -> trùng RE Q22: Specifications meet the requirements (A).",
    "Thấy 'two types of strong cohesion' -> trùng RE Q3: Object, functional (C).",
    "Thấy 'measure progress, validated learning' (Lean Startup) -> thuật ngữ riêng của Eric Ries = Innovation accounting (B).",
    "Thấy 'replacement machine running and ready' -> đã bật chạy sẵn = Warm standby (B); phân biệt với Cold backup (setup lại từ đầu).",
    "Thấy 'Online banking system' -> nhiều client truy cập server ngân hàng = Client-Server Model (C).",
    "Thấy 'Elements described in a design pattern' -> thấy 'All of the others' trong SWE201c thường là đáp án đúng (D).",
    "Thấy 'WRSPM stands for' -> nhớ đúng thứ tự 5 chữ cái: World, Requirement, Specification, Program, Machine (B).",
    "Thấy 'Define stage in design thinking' -> Empathize (thấu cảm) -> Define (phát biểu rõ vấn đề 'Articulating the problem') = A.",
    "[CÂU PHỦ ĐỊNH NOT] Thấy 'NOT a limitation of waterfall' -> 'not suitable for big projects' (D) là SAI vì Waterfall hợp dự án lớn -> chọn D.",
    "Thấy 'minimizing side effects in methods' -> giảm tác dụng phụ để giảm tải nhận thức và lỗi ('Reduce cognitive load and errors') = B.",
    "Thấy 'challenge of adopting Agile vs predictive' -> Agile cần khách hàng tương tác liên tục nên thách thức là 'Difficulty in stakeholder collaboration' (C).",
    "Thấy 'First step in Lean Startup cycle' -> nhớ đúng thứ tự Build -> Measure -> Learn nên bước 1 là Build (B).",
    "Thấy 'Definition of software quality' -> theo đáp án đề SWE201c FE chọn Reliability (B).",
    "Thấy 'Three types of loose coupling' -> nhớ bộ ba lỏng: Data, Message, None (C).",
    "Thấy 'ensuring high quality software in Agile' -> chọn bộ ba kỹ thuật Agile chuẩn: Code reviews + CI + Automated Testing (A).",
    "[CÂU CỰC TRỊ LEAST] Thấy 'LEAST desirable' -> chọn Temporal cohesion ('occurs around the same time') = C.",
    "Thấy 'code written by two programmers at one machine' -> 2 người 1 máy = Pair Programming (A).",
    "[CÂU PHỦ ĐỊNH FALSE] Thấy 'Which statement is false' (Observer Pattern) -> câu nói Subject CẤM truyền chính nó cho Observer là SAI = A.",
    "Thấy 'Steps in each Spiral Model cycle' -> chọn cả 3 bước: Define objectives + Evaluate risks + Develop & test prototype (A, B, C).",
    "Thấy 'Deliver working software frequently' -> trùng RE Q41: không cần luôn lên production, phát hành lấy feedback (B).",
    "[CÂU PHỦ ĐỊNH NOT] Thấy 'NOT true for Waterfall, V-model and Sashimi' -> cả 3 đều tệ cho startup ý tưởng mới -> chọn C.",
    "Thấy 'Effective element of waterfall' -> trùng RE Q4: Documentation is produced in each phase (A).",
    "Thấy 'Functional requirement statement' -> tìm mô tả hành động tính năng cụ thể: 'log in with username and password' (A).",
    "Thấy 'Key benefit of Agile' -> Agile nổi bật ở khả năng thích ứng khi 'manage changing priorities' (C).",
    "Thấy 'Danger of deferring quality controls to late stages' -> dồn QA về cuối làm tăng 'rework and technical debt' (B).",
    "Thấy 'Working software is the primary measure of progress' -> đo bằng tính năng đã giao thực tế ('5 of 10 features delivered') = A.",
    "Thấy 'Degree to which elements of a module belong together' -> định nghĩa Cohesion (B).",
    "Thấy 'Scrum approach to documentation' -> Scrum chỉ viết tài liệu cần thiết để hỗ trợ phát triển/sử dụng (B).",
    "Thấy 'Cohesion describes...' -> trùng Q21: 'How well everything within a module fits together' (A)."
]

assert len(sp26_fe_existing) == 50 and len(tips_sp26_fe) == 50
assert len(swe201_re_existing) == 50 and len(tips_swe201_re) == 50
assert len(swe201_fe_existing) == 50 and len(tips_swe201_fe) == 50

out_p2 = []
for item, tip in zip(sp26_fe_existing, tips_sp26_fe):
    txt = item["text"].strip()
    assert "Đáp án:" in txt and "Giải thích:" in txt
    out_p2.append({"op": "set-notes", "slide": item["slide"], "text": f"{txt}\nMẹo: {tip}"})

for item, tip in zip(swe201_re_existing, tips_swe201_re):
    txt = item["text"].strip()
    assert "Đáp án:" in txt and "Giải thích:" in txt
    out_p2.append({"op": "set-notes", "slide": item["slide"], "text": f"{txt}\nMẹo: {tip}"})

for item, tip in zip(swe201_fe_existing, tips_swe201_fe):
    txt = item["text"].strip()
    assert "Đáp án:" in txt and "Giải thích:" in txt
    out_p2.append({"op": "set-notes", "slide": item["slide"], "text": f"{txt}\nMẹo: {tip}"})

(base / "notes_152_201_tips.json").write_text(json.dumps(out_p2[0:50], ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_202_251_tips.json").write_text(json.dumps(out_p2[50:100], ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_252_301_tips.json").write_text(json.dumps(out_p2[100:150], ensure_ascii=False, indent=2), encoding="utf-8")

# Combined 300 slides
all_300 = json.loads((base / "notes_2_51_tips.json").read_text(encoding="utf-8")) \
        + json.loads((base / "notes_52_101_tips.json").read_text(encoding="utf-8")) \
        + json.loads((base / "notes_102_151_tips.json").read_text(encoding="utf-8")) \
        + out_p2
(base / "notes_2_301_tips.json").write_text(json.dumps(all_300, ensure_ascii=False, indent=2), encoding="utf-8")
print("Part 2 built: 150 slides (152..301). Total combined:", len(all_300))
