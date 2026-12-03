import json
import pathlib

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")

su26_re_existing = json.loads((base / "batch_notes.json").read_text(encoding="utf-8"))
su26_fe_existing = json.loads((base / "notes_52_101_explain.json").read_text(encoding="utf-8"))
sp26_re_existing = json.loads((base / "notes_102_151_explain.json").read_text(encoding="utf-8"))

# 50 mẹo cho SWE202c - SU26 - RE (Slides 2..51)
tips_su26_re = [
    "Thấy 'managing attributes' -> chọn 3 ý kỹ thuật (mục đích lớp, kiểu dữ liệu, nhất quán domain); loại 2 mẹo hình thức vô nghĩa (thứ tự A-Z, độ dài tên).",
    "Thấy 'boundary testing' -> bắt ngay từ khóa rìa/biên miền giá trị (edge / min-max); dạng chuẩn 1 đáp án chọn A.",
    "Thấy 'Requirements Worksheet' -> chọn 3 ý tổ chức, theo dõi thay đổi, giao tiếp; loại câu cực đoan 'replaces tech specs' và 'eliminates communication'.",
    "Thấy 'primary benefit of Agile' -> bắt từ khóa 'adapt to change / flexibility'; loại câu hứa chắc 'guarantees on-time' và 'extensive documentation'.",
    "Thấy 'configuration management tools' -> bắt từ khóa 'consistency across environments'; chọn A.",
    "Thấy 'multiplicity in UML' -> bắt ngay tỷ lệ số lượng như 'One to many'; loại Private (visibility), Abstract (class), Extends (inheritance).",
    "Thấy 'validate system requirements' -> chọn 3 ý chủ động (review thường xuyên, rõ ràng không mơ hồ, workshop); loại 'ignoring feedback' và 'only documenting'.",
    "Thấy 'movie shop' (analysis & design) -> chọn 3 việc kỹ thuật cốt lõi (user reqs, use case, testing); loại 'outsourcing all' và 'solely aesthetics'.",
    "Thấy 'flow graph' -> nhớ cặp bài trùng Flow graph = Cyclomatic complexity / independent paths; bỏ qua UI, màu sắc, mạng.",
    "Thấy 'Observer Pattern' -> chọn 3 ý: thông báo thay đổi, event-driven, đăng ký/hủy động; loại 'tightly coupled' và 'only GUI'.",
    "Thấy 'key components of project plan' -> bắt cụm 'structured framework for scheduling & resource allocation'; loại các từ tuyệt đối 'eliminates all risks / guarantees budget'.",
    "Thấy 'banking application structure' -> hỏi cấu trúc tĩnh (structure) = Class Diagram (chọn A); Sequence/Activity/State là hành vi động.",
    "Thấy 'responsibility of project manager' -> bắt từ khóa 'Coordinating tasks'; PM điều phối, không trực tiếp code/test/UI.",
    "Thấy 'Factory Pattern' + 'Open-Closed' -> bắt cụm 'open for extension, closed for modification'; chọn A.",
    "Thấy 'version control' -> bắt từ khóa 'manage/track code changes over time'; loại 'reduces developers' và 'eliminates docs'.",
    "[NGOẠI LỆ chọn B] Thấy 'movie shop' + 'understanding customer behavior' -> bắt ngay 'Customer segmentation'; đừng chọn theo quán tính A!",
    "Thấy 'process and people quality' -> chọn 2 yếu tố nội bộ (giao tiếp hiệu quả, đào tạo liên tục); loại brand, marketing, phần cứng.",
    "Thấy 'Generative AI in coding' -> chọn 3 ý hỗ trợ (tự động hóa việc lặp, sinh code từ user story, tối ưu code); loại 'replaces human developers'.",
    "Thấy 'comparing to previous similar projects' -> 'similar' = Analogous estimation (ước lượng tương tự); chọn A.",
    "Thấy 'primary purpose of software testing' -> nhớ bản chất: testing = tìm/phát hiện lỗi (identify defects); chọn A.",
    "Thấy 'real-world implementation' -> chọn yếu tố kỹ thuật 'scalability' (mở rộng chịu tải); loại 'solely aesthetics', 'avoiding all libraries', 'any cost'.",
    "Thấy 'completeness and consistency' (validating reqs) -> chọn 3 ý chuẩn: peer reviews, traceability, automated tools; loại 'ignoring feedback'.",
    "Thấy 'retrospective meeting' -> bắt cụm 'reflect on past iterations and improve'; chọn A.",
    "[NGOẠI LỆ chọn C] Thấy 'Generalization' trong UML Class Diagram -> nhớ ký hiệu 'solid line + hollow arrowhead' (nét liền + tam giác rỗng).",
    "Thấy 'identifying and understanding requirements in document' -> chọn 3 bước phân tích tài liệu; loại bước pha sau (coding, deployment).",
    "[NGOẠI LỆ chọn B] Thấy 'varying algorithm implementations' -> thay đổi thuật toán linh hoạt = Strategy Pattern; nhớ Singleton (1 instance), Decorator (bọc thêm), Observer (thông báo).",
    "Thấy 'creating a domain model' -> chọn 3 ý dữ liệu miền (entities, relationships, attributes); loại UI design và 'ignoring business rules'.",
    "Thấy 'manage large software systems (select 3)' -> chọn bộ ba vàng: Modularity + Version Control + CI; loại 'skipping docs / ad-hoc testing'.",
    "Thấy 'Ethical considerations when deploying AI' -> chọn bộ ba đạo đức quen thuộc: Bias + Privacy + Job displacement; lặp lại ở nhiều đề.",
    "Thấy 'difference between testing and debugging' -> nhớ cặp ngắn gọn: Testing = identifies/finds errors, Debugging = fixes them; chọn A.",
    "Thấy 'Refactoring techniques' -> chọn 3 kỹ thuật làm sạch code (Extract Method, Rename Variable, Remove Duplicated Code); loại 'obfuscate' và 'increase nesting'.",
    "Thấy 'abstraction in use case analysis' -> bắt cụm 'simplifies complex systems by focusing on higher-level operations'; chọn A.",
    "Thấy 'Metrics to measure software quality' -> chọn 3 chỉ số kỹ thuật (Defect density, Code churn, MTTF); loại chỉ số kinh doanh/nhân sự (market share, employee satisfaction).",
    "Thấy 'acceptance testing' (movie shop) -> bắt từ khóa 'user expectations / business requirements'; không chọn code coverage hay speed.",
    "Thấy 'primary goal of risk assessment' -> bắt cặp 'likelihood and impact' (xác suất & tác động); loại 'eliminate all risks'.",
    "Thấy 'equivalence partitioning' -> chọn 3 ý kỹ thuật chia vùng/biên giảm test case; loại load testing và UI design.",
    "Thấy 'requirements analysis' (select 3) -> chọn bộ ba pha Requirement: Stakeholder interviews + Use case diagrams + User stories; loại DB schema và unit test.",
    "[NGOẠI LỆ chọn D] Thấy 'extension points' trong use case -> nhớ từ khóa 'optional paths / flexibility'; chọn D.",
    "Thấy 'Mediator Pattern' -> bắt từ khóa 'centralized / mediates communication' (trung gian); loại Bridge (abstraction), Factory (tạo đối tượng), Singleton.",
    "Thấy 'purpose of system analysis and design' -> chọn phương án cân bằng: 'effective software systems meeting needs'; loại 'latest tech / more complex'.",
    "Thấy 'advantage of generative AI tools' -> bắt từ khóa 'automating repetitive tasks'; loại câu cực đoan '100% accuracy / eliminates debugging'.",
    "Thấy 'movie shop' + 'customer and transaction data' -> chọn 3 kỹ thuật CSDL giao dịch (Normalization, Integrity, Security); loại Data mining & Data warehousing.",
    "Thấy 'ethical consideration integrating AI' -> ưu tiên hàng đầu luôn là 'Data privacy and protection'; loại lợi nhuận, phức tạp, thay thế người.",
    "Thấy 'evaluating functionality against requirements' -> chọn bộ ba kiểm chứng: Traceability + Validation + Verification; loại 'skipping performance' hay 'UI only'.",
    "Thấy 'ethical and regulatory compliance in AI' -> chọn 3 nguyên tắc tích cực: Privacy + Transparency + Accountability; loại 2 câu tiêu cực.",
    "Thấy 'defining design goals for quality' -> gốc mọi mục tiêu chất lượng là 'Stakeholder requirements'; chọn A.",
    "[NGOẠI LỆ chọn D] Thấy 'preconditions and postconditions' -> nhớ cặp 'initial state & expected outcomes'; chọn D.",
    "[NGOẠI LỆ chọn D] Thấy 'significance of software engineering' -> bắt cụm dài đầy đủ 'framework for organizing, planning, and executing projects efficiently'; lặp lại ở SP26-RE Q21.",
    "Thấy 'roles in Scrum' -> chỉ có đúng 3 vai trò chuẩn: Scrum Master, Product Owner, Development Team; loại chức danh ngoài (Coordinator, QA Manager).",
    "Thấy 'defensive programming' -> chọn 3 lá chắn an toàn: Input validation + Error handling + Assertions; loại obfuscate và chỉ tối ưu tốc độ."
]

# 50 mẹo cho SWE202c - SU26 - FE (Slides 52..101)
tips_su26_fe = [
    "Thấy 'essential activity during requirements analysis' -> ưu tiên 'Engaging with end users'; loại code ngay hay bỏ tài liệu.",
    "Thấy 'correct common issues in requirement specs' -> chọn 3 việc chuẩn hóa: Review, Testable, Clear/consistent language; loại câu mặc định đúng hay để mơ hồ.",
    "Thấy 'Observer Pattern' -> bắt ngay 'notified of changes' (thông báo khi đổi trạng thái); chọn A.",
    "Thấy 'purpose of Scrum' -> bắt cụm 'framework... iterative progress'; loại programming language, DBMS, testing tool.",
    "Thấy 'role of a control class' -> nhớ mô hình BCE: Control đứng giữa điều phối Boundary và Entity; chọn A.",
    "Thấy 'reviews and configuration management' -> chọn lợi ích thực tế 'Enhanced collaboration'; không chọn giảm ngân sách hay rút deadline tức thì.",
    "Thấy 'loop testing' -> nhớ cặp cố định: Entry/exit conditions + Initialization of loop variables = A, C (lặp lại ở SP26-FE Q45).",
    "[NGOẠI LỆ chọn C] Thấy 'identifying and describing actors' -> nhắc tới Actor là chọn ngay Use case diagram (C)!",
    "Thấy 'designing classes (movie shop)' -> chọn 3 nguyên lý OOP chuẩn: Encapsulation + SRP + Open/Closed; loại ngay 'Global Variable'.",
    "Thấy 'developing testable requirements' -> bước đầu phải xác định 'key functionalities needed'; loại 'ignoring edge cases' và 'developing code before reqs'.",
    "Thấy 'evaluating and refining AI outputs' -> chọn 3 ý kiểm chứng tích cực (real-world scenarios, domain experts, benchmarks); loại 'assuming all correct' và 'discarding without analysis'.",
    "Thấy 'requirements gathered are consistent and effective' -> chọn 3 hành động giao tiếp/kiểm chứng (regular comm, cross-verification, feedback loops); loại unstructured & avoiding changes.",
    "Thấy 'difference between SE and Computer Science' -> SE = practical application (ứng dụng thực tiễn); chọn A.",
    "Thấy 'enhance implementation of real-world software' -> chọn 3 thực hành chuẩn: Incremental + Modular + CI/testing; loại single-threaded cho mọi app và ignoring feedback.",
    "Thấy 'Bridge Pattern' -> chọn đủ 2 ý: tách abstraction khỏi implementation (A) + hoán đổi linh hoạt (B); loại Singleton (C).",
    "Thấy 'design patterns in addressing NFRs' -> chọn phương án cân bằng 'proven solutions... performance and scalability'; loại từ cực đoan 'guarantee / replace testing / complete elimination'.",
    "Thấy 'roles & responsibilities in project planning' -> chọn 3 vai trò chuẩn PM + BA + QA (A, B, C); loại các cặp sai vai (DBA làm UI, Sales theo tiến độ, Network Engineer chọn ngôn ngữ).",
    "Thấy 'God Class' -> bắt 2 dấu hiệu kinh điển: ôm kiểm soát mọi thứ (centralizes control) + vi phạm SRP (too many responsibilities) = A, B.",
    "Thấy 'differences between black box, white box, regression' -> chọn 3 định nghĩa chuẩn A, B, D; loại C ('only at the end') và E ('white box = functional').",
    "Thấy 'managing IT project scope & requirements' -> chọn 3 ý chủ động (clear objectives, engage stakeholders, review/update scope); loại 'avoiding changes' và 'minimizing involvement'.",
    "Thấy 'differentiate ternary and binary associations' -> phân biệt bằng 'number of classes involved' (3 lớp vs 2 lớp); chọn A.",
    "Thấy 'components of UML diagrams' -> chọn 3 biểu đồ chuẩn UML (Class, Sequence, Use case); loại Gantt chart và Flowchart.",
    "Thấy 'components of a decision tree' -> nhớ bộ ba kinh điển: Nodes + Edges + Leaves = A, B, C (lặp lại ở SP26-FE Q43).",
    "Thấy 'scenarios requiring UML modeling' -> chọn 3 bối cảnh kỹ thuật (designing new app, re-engineering, communicating architecture); loại user manual và market analysis.",
    "Thấy 'key components of software development process' -> chọn cả 4 pha SDLC (A, B, C, D); loại giá bán (E) và marketing/sales (F).",
    "Thấy 'change management vs version control' -> nhớ cặp đối xứng: Change mgmt = process; Version control = code history (A).",
    "[NGOẠI LỆ chọn B] Thấy 'challenge posed by generative AI to society' -> nhớ ngay B: Lack of transparency (thiếu minh bạch); loại các câu ngược đời (giảm internet, tăng lao động tay chân).",
    "Thấy 'reason for utilizing metrics' -> bắt cụm 'provide quantitative data' (dữ liệu định lượng); loại 'replace testing / automatically ensure compliance'.",
    "Thấy 'retrospective meeting' -> bắt cụm 'reflect on past iterations and improve'; chọn A.",
    "[NGOẠI LỆ chọn B] Thấy 'grouping related functionalities into use cases' -> từ khóa là 'Identifying common goals' (mục tiêu chung) = B.",
    "Thấy 'AI enhances decision-making & operational efficiency' -> bắt cụm 'analyzing large datasets -> actionable insights'; loại 'replacing all humans / without any risk'.",
    "[NGOẠI LỆ chọn B] Thấy 'purpose of applying constraints in UML' -> Constraints = 'specify conditions and rules' = B (lặp lại ở SP26-RE Q20).",
    "Thấy 'effectiveness of prompts' -> bắt từ khóa 'Clarity and relevance'; loại 'short regardless of content' và 'complex vocabulary'.",
    "Thấy 'identify and fix bugs (Select THREE)' -> chọn 3 cách tích cực: Breakpoints + Code review + Logging (A, B, C); loại ignoring warnings và reducing comments.",
    "Thấy 'use case specification for video shop (Select 3)' -> chọn 3 phần đặc tả nghiệp vụ: Actors + Preconditions + Main success scenario (A, B, C); loại code & DB schema.",
    "Thấy 'movie shop' + 'seasonal movie rentals' -> bắt từ khóa chiến lược kho 'Just-In-Time (JIT)' = A.",
    "Thấy 'association class' (student-course) -> nhớ đúng tên gọi trong đáp án A: 'connecting two classes with an association class'.",
    "Thấy 'requirements modeling techniques' -> chọn 3 kỹ thuật vẽ mô hình (Use Case, ERD, Class Diagrams) = A, B, E; loại Refactoring & Automated Testing.",
    "Thấy 'participants in code review (Select 2)' -> chọn đúng 2 người liên quan code: Code author + Peer reviewers (A, B); loại khách hàng, marketing, PM.",
    "Thấy 'effective prompting techniques' -> chọn 3 ý: rõ ràng/cụ thể, ngữ cảnh/ràng buộc, tinh chỉnh lặp = A, B, E; loại 'ambiguous' và 'avoiding examples'.",
    "Thấy 'identifying nonfunctional requirements' -> NFR đo chất lượng vận hành = 'System performance metrics' (A); UI/Team/Names không phải trọng tâm NFR.",
    "[NGOẠI LỆ chọn C] Thấy 'assessing risk impact on project scope' -> chọn ngay 'Running a risk assessment workshop' (C).",
    "Thấy 'unit testing' -> bắt từ khóa 'individual components' (đơn vị riêng lẻ); chọn A.",
    "Thấy 'state machine diagram (movie rental)' -> chọn bộ ba thành phần chuẩn: States + Transitions + Initial/final states (A, B, C); loại DB schema & UI.",
    "Thấy 'principles that are key practices in SE' -> chọn 3 khái niệm phần mềm thật (Encapsulation + Iterative development + Requirement analysis = A, B, C); loại ngay Quantum & Biological!",
    "Thấy 'analyzing key implementation strategies' -> chọn 3 thực hành tốt: Code review + Pair programming + Design patterns = A, B, E; loại outdated docs & ignoring feedback.",
    "Thấy 'regression testing' -> bắt cụm 'recent code changes have not adversely affected existing functionalities' (A).",
    "Thấy 'standards in QA' -> bắt cặp từ khóa cân bằng 'consistency and reliability' (A); loại câu cực đoan 'eliminate debugging / guarantee success'.",
    "Thấy 'independent paths in a flow graph' -> thấy flow graph / independent paths = Basis path testing (A).",
    "Thấy 'interpret detailed specifications of use cases' -> chọn 3 ý liên quan nghiệp vụ (system reqs, flow logic, user interactions = A, B, D); loại lập trình & debug."
]

# 50 mẹo cho SWE202c - SP26 - RE (Slides 102..151)
tips_sp26_re = [
    "Thấy 'key components of a software project plan' -> bắt cụm 'structured framework for scheduling & resource allocation' (A); trùng ý SU26-RE Q11.",
    "Thấy 'correcting requirement issues early' -> chọn lợi ích kinh điển 'Reduces costly revisions during later phases' (A).",
    "Thấy 'key principles of modularity' -> chọn 3 trụ cột module hóa: Encapsulation + Decoupling + Reusable components (A, C, E).",
    "Thấy 'Strategy Pattern: encapsulating varying behaviors' -> bắt từ khóa 'Flexibility: behaviors change independently of clients' (A).",
    "Thấy 'white box testing' -> bắt từ khóa 'internal logic and structure' (A); phân biệt với Black box (outputs/functionality).",
    "Thấy 'Core Agile principles' -> chọn bộ 3 giá trị Agile Manifesto: Customer collaboration + Responding to change + Working software (A, B, C).",
    "Thấy 'rule-based chatbot' -> bắt cụm 'process user inputs... predefined rules' (A).",
    "Thấy 'responsibility of project manager' -> bắt cụm 'Coordinating tasks and activities among team members' (A).",
    "Thấy 'Observer Pattern: decoupling Subject and Observer' -> chọn cơ chế đăng ký qua giao diện 'Interface for observers to register with subjects' (A).",
    "Thấy 'best statement describing unit testing' -> bắt ngay 'Focuses on individual components' (A).",
    "Thấy 'Multiplicities in UML diagrams' -> định nghĩa số thực thể liên kết giữa 2 lớp ('How many instances of one class...'); chọn A.",
    "Thấy 'Acceptance testing techniques (movie shop)' -> chọn 3 kỹ thuật gắn khách hàng/nghiệp vụ: User story validation + Scenario-based + Stakeholder feedback (A, B, E).",
    "Thấy 'focus of effective code reviews' -> bắt cặp vàng 'Code readability and maintainability' (A).",
    "Thấy 'practices in requirements analysis' -> chọn bộ ba quen thuộc: Stakeholder interviews + Use case diagrams + Detailed user stories (A, B, D).",
    "Thấy 'acting as placeholder' -> từ khóa 'placeholder' (đại diện/kiểm soát truy cập) = Proxy Pattern (A).",
    "Thấy 'analysis and design (movie shop)' -> chọn 3 yếu tố nghiệp vụ cửa hàng: Customer demographics + Inventory turnover + Seasonal demand (A, B, D).",
    "[NGOẠI LỆ chọn C] Thấy 'scenario where system responds to input and changes state' -> chọn đúng tên khái niệm 'Use Case Scenario' (C).",
    "Thấy 'roles contributing to project planning' -> chọn 3 vai trò chuẩn: PM + BA + QA (A, B, C).",
    "Thấy 'validating business requirements' -> kiểm thử theo yêu cầu nghiệp vụ không cần xem code = Black box testing (A).",
    "[NGOẠI LỆ chọn B] Thấy 'purpose of constraints in UML class diagrams' -> chọn B ('Specify conditions and rules'); trùng SU26-FE Q32.",
    "[NGOẠI LỆ chọn D] Thấy 'significance of understanding software engineering' -> chọn D ('Framework for organizing, planning, executing...'); trùng SU26-RE Q48.",
    "Thấy 'elements of a use-case model' -> chọn 3 thành phần mô hình hóa: Actors/interactions + Scenarios + System boundaries (A, B, D).",
    "Thấy 'Generative AI vs traditional AI' -> GenAI = creates new content; Traditional AI = pattern recognition (A).",
    "Thấy 'use case specification (video shop) - 3' -> chọn bộ ba quen thuộc: Actors + Preconditions + Main success scenario (A, B, C).",
    "Thấy 'data analytics improves decision-making' -> bắt cụm 'Actionable insights from patterns and trends' (A).",
    "Thấy 'implementation phase - 2' -> chọn 2 việc pha cài đặt: Coding & integration + Testing & debugging (A, B).",
    "Thấy 'why abstraction is significant in use case analysis' -> bắt cụm 'Simplifies complex systems... higher-level operations' (A); trùng SU26-RE Q32.",
    "Thấy 'primary focus of black box testing' -> bắt cụm 'Verifying outputs against expected results' (A).",
    "Thấy 'problem-solving skills in software projects' -> bước đầu luôn là 'Understand the context and constraints' (A).",
    "[NGOẠI LỆ chọn C] Thấy 'State machine diagrams in movie shop scenario' -> bắt cụm 'Clear visualization of system states and transitions' (C).",
    "Thấy 'Java best practice for clean, maintainable code' -> chọn 'Using meaningful variable names' (A).",
    "Thấy 'ChatGPT assists in Java programming' -> chọn 'Explaining programming concepts and debugging code' (A).",
    "Thấy 'techniques for analyzing implementation strategies' -> chọn bộ ba: Code review + Pair programming + Design patterns (A, B, E); trùng SU26-FE Q46.",
    "Thấy 'differentiating ternary vs binary associations' -> phân biệt 'By the number of classes involved' (A); trùng SU26-FE Q21.",
    "Thấy 'standards in software QA' -> bắt cặp 'consistency and reliability' (A); trùng SU26-FE Q48.",
    "Thấy 'UML diagrams for dynamic behavior' -> nhớ 3 biểu đồ ĐỘNG: Sequence + Activity + State machine (A, B, E).",
    "Thấy 'sequence for basis path testing (movie shop)' -> nhớ đúng 3 bước tuần tự: Flow graph -> Cyclomatic complexity -> Execute paths (A).",
    "Thấy 'fundamental components of a software project plan' -> chọn 3 trụ cột kế hoạch: Timeline/milestones + Cost estimation + Risk management (A, B, D).",
    "Thấy 'role of change management' -> bắt cụm 'smooth transitions during software updates' (A).",
    "Thấy 'why differentiate ternary and binary associations' -> mục đích để 'accurately represent complex relationships' (A).",
    "Thấy 'Change management vs version control' -> Change mgmt = process; Version control = code history (A); trùng SU26-FE Q26.",
    "Thấy 'main purpose of Proxy Design Pattern' -> bắt cụm 'Control access to another object' (A).",
    "Thấy 'regulatory compliance in AI' -> bắt cặp 'legal standards and ethical guidelines' (A).",
    "[NGOẠI LỆ chọn D] Thấy 'role of extension points in a use case' -> bắt từ khóa 'optional paths' = D; trùng SU26-RE Q38.",
    "Thấy 'key characteristic of Unified Process' -> từ khóa của UP là 'Iterative development' (phát triển lặp) = A.",
    "Thấy 'Generalization/inheritance in banking UML' -> chọn 3 đối tượng có cha-con chung đặc tính: Account types + Customer statuses + Loan types (A, C, E).",
    "Thấy 'impact of cohesion in class design' -> nhớ quy tắc vàng: High cohesion = easier to maintain and understand (A).",
    "Thấy 'design goals for software quality' -> bắt cặp mục tiêu chất lượng 'enhancing reliability and performance' (A).",
    "Thấy 'applying course concepts in practice' -> bắt cụm 'Alignment with real-world scenarios' (A).",
    "Thấy 'primary reason for using metrics' -> bắt cụm 'Provide quantitative data' (A); trùng SU26-FE Q28."
]

assert len(su26_re_existing) == 50 and len(tips_su26_re) == 50
assert len(su26_fe_existing) == 50 and len(tips_su26_fe) == 50
assert len(sp26_re_existing) == 50 and len(tips_sp26_re) == 50

out_p1 = []
for item, tip in zip(su26_re_existing, tips_su26_re):
    txt = item["text"].strip()
    assert "Đáp án:" in txt and "Giải thích:" in txt
    out_p1.append({"op": "set-notes", "slide": item["slide"], "text": f"{txt}\nMẹo: {tip}"})

for item, tip in zip(su26_fe_existing, tips_su26_fe):
    txt = item["text"].strip()
    assert "Đáp án:" in txt and "Giải thích:" in txt
    out_p1.append({"op": "set-notes", "slide": item["slide"], "text": f"{txt}\nMẹo: {tip}"})

for item, tip in zip(sp26_re_existing, tips_sp26_re):
    txt = item["text"].strip()
    assert "Đáp án:" in txt and "Giải thích:" in txt
    out_p1.append({"op": "set-notes", "slide": item["slide"], "text": f"{txt}\nMẹo: {tip}"})

# Split into 3 clean 50-op batches matching Slide blocks
(base / "notes_2_51_tips.json").write_text(json.dumps(out_p1[0:50], ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_52_101_tips.json").write_text(json.dumps(out_p1[50:100], ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_102_151_tips.json").write_text(json.dumps(out_p1[100:150], ensure_ascii=False, indent=2), encoding="utf-8")
print("Part 1 built: 150 slides (2..151)")
