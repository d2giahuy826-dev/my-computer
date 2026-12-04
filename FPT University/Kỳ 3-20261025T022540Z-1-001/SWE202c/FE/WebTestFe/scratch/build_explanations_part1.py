import json
import pathlib

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
slides = json.loads((base / "slides_52_301.json").read_text(encoding="utf-8"))

# Slides 52..101 (index 0..49 in slides_52_301.json): SWE202c - SU26 - FE (Q1..Q50)
su26_fe = [
    ("A", "Hoạt động cốt lõi khi phân tích yêu cầu là trao đổi trực tiếp với người dùng cuối để thu thập yêu cầu chi tiết. Code ngay, chỉ nhìn đặc tả kỹ thuật hay bỏ qua tài liệu đều dễ làm sai lệch nhu cầu thực."),
    ("A, B, D", "Để khắc phục lỗi thường gặp trong đặc tả yêu cầu cần rà soát kỹ (review & revision), đảm bảo mọi yêu cầu đều kiểm thử được (testable) và dùng ngôn ngữ rõ ràng, nhất quán. C và E sai vì không thể mặc định yêu cầu đã đúng hay để sự mơ hồ sang giai đoạn sau."),
    ("A", "Đặc trưng cốt lõi của Observer Pattern là cơ chế thông báo tự động: khi Subject thay đổi trạng thái, các Observer đăng ký sẽ nhận thông báo. Nó không tạo đối tượng (Factory) hay tách đối tượng hoàn toàn độc lập."),
    ("A", "Scrum là một framework quản lý dự án Agile tập trung vào phát triển lặp (iterative progress) theo các Sprint ngắn. Nó không phải ngôn ngữ lập trình, hệ quản trị CSDL hay công cụ test tự động."),
    ("A", "Theo mô hình Boundary–Control–Entity (BCE), Control class điều phối luồng xử lý giữa Boundary (giao diện) và Entity (dữ liệu/nghiệp vụ). Nó không trực tiếp vẽ UI hay chỉ lưu dữ liệu như Entity."),
    ("A", "Review và quản lý cấu hình (CM) giúp quy trình chuẩn hóa, minh bạch và tăng cường sự phối hợp giữa các thành viên trong nhóm. Chúng không tự động giảm ngân sách, rút ngắn deadline hay bỏ bớt tài liệu."),
    ("A, C", "Khi kiểm thử vòng lặp (loop testing), trọng tâm là kiểm tra điều kiện vào/thoát vòng lặp (entry/exit) và giá trị khởi tạo biến đếm để tránh lặp vô hạn hoặc sai số lần lặp. B và D không phải điều kiện kiểm thử logic vòng lặp."),
    ("C", "Use case diagram giúp xác định và mô tả các Actor (tác nhân tương tác với hệ thống) cùng các ca sử dụng liên quan. DFD mô tả luồng dữ liệu, ERD mô tả thực thể–quan hệ dữ liệu."),
    ("A, B, D", "Thiết kế lớp chuẩn OOP áp dụng đóng gói (Encapsulation), đơn trách nhiệm (SRP) và đóng/mở (Open/Closed). Cần tránh biến toàn cục (C) vì gây phụ thuộc chặt; E không phải nguyên lý OOP chuẩn."),
    ("A", "Để xây dựng yêu cầu kiểm thử được từ phát biểu bài toán, bước quan trọng đầu tiên là xác định đúng các chức năng cốt lõi cần có. Bỏ qua biên, chỉ chú trọng UI hay code trước khi rõ yêu cầu đều phản tác dụng."),
    ("A, B, E", "Đánh giá và tinh chỉnh đầu ra AI cần: kiểm thử với kịch bản thực tế, cải tiến dựa trên phản hồi chuyên gia miền và đối chiếu với chuẩn đánh giá (benchmark). Tin tuyệt đối (C) hay vứt bỏ không phân tích (D) đều sai."),
    ("A, B, D", "Để yêu cầu nhất quán và hiệu quả cần trao đổi thường xuyên với stakeholder, kiểm chứng chéo trong nhóm và có vòng phản hồi liên tục. Ghi tài liệu phi cấu trúc (C) và khóa cứng không cho đổi (E) gây sai lệch."),
    ("A", "Điểm khác biệt chính: Software Engineering chú trọng ứng dụng thực tiễn để xây dựng, vận hành phần mềm đáp ứng bài toán thực tế; Computer Science thiên về nền tảng lý thuyết, thuật toán và tính toán."),
    ("A, B, E", "Để nâng cao hiệu quả triển khai phần mềm thực tế nên phát triển tăng trưởng (incremental), thiết kế module hóa và tích hợp/kiểm thử liên tục (CI/testing). Bắt buộc đơn luồng (C) hay phớt lờ phản hồi (D) đều sai."),
    ("A, B", "Bridge Pattern tách phần trừu tượng (abstraction) khỏi phần cài đặt (implementation) để hai phần có thể thay đổi độc lập và hoán đổi linh hoạt. C là Singleton; E gần với Observer/Mediator."),
    ("A", "Design pattern cung cấp giải pháp kiến trúc đã được kiểm chứng để nâng cao các yêu cầu phi chức năng (NFR) như hiệu năng, khả năng mở rộng, bảo trì. Chúng không thay thế kiểm thử hay đảm bảo sạch 100% bug."),
    ("A, B, C", "Trong lập kế hoạch dự án: Project Manager căn chỉnh mục tiêu dự án, Business Analyst thu thập/định nghĩa yêu cầu, QA đảm bảo sản phẩm đạt chuẩn. DBA không thiết kế UI; Sales và Network Engineer không giữ các vai trò trên."),
    ("A, B", "God Class là anti-pattern chỉ một lớp ôm đồm quá nhiều trách nhiệm, tập trung quyền kiểm soát nhiều phần của chương trình và vi phạm nguyên lý Single Responsibility (SRP)."),
    ("A, B, D", "Black box kiểm thử đầu vào/đầu ra không cần biết code bên trong; White box kiểm tra logic/cấu trúc nội bộ; Regression đảm bảo code mới không làm hỏng tính năng cũ. C sai vì regression chạy nhiều lần; E sai vì functional testing là black box."),
    ("A, B, D", "Quản lý phạm vi và yêu cầu dự án hiệu quả cần: xác định rõ mục tiêu, gắn kết stakeholder xuyên suốt vòng đời và rà soát/cập nhật phạm vi định kỳ. Tránh mọi thay đổi (C) hay giảm giao tiếp (E) đều sai."),
    ("A", "Phân biệt liên kết nhị phân (binary - 2 lớp) và tam phân (ternary - 3 lớp) dựa vào số lượng lớp tham gia vào mối liên kết đó."),
    ("A, B, D", "Class diagram, Sequence diagram và Use case diagram đều thuộc chuẩn UML. Gantt chart (quản lý tiến độ) và Flowchart (lưu đồ thuật toán) không phải biểu đồ UML."),
    ("A, B, C", "Cấu trúc cây quyết định (Decision Tree) gồm: Nodes (nút đại diện thuộc tính/điều kiện), Edges/Branches (nhánh kết quả của điều kiện) và Leaves (lá chứa quyết định/dự đoán cuối cùng). Layers và Clusters không phải thành phần cây quyết định."),
    ("A, B, C", "Mô hình hóa UML phù hợp khi thiết kế ứng dụng mới, tái cấu trúc/tái kỹ nghệ hệ thống sẵn có và truyền đạt kiến trúc phức tạp. Viết hướng dẫn sử dụng hay phân tích thị trường không cần UML."),
    ("A, B, C, D", "Quy trình phát triển phần mềm gồm 4 hoạt động kỹ thuật cốt lõi: thu thập yêu cầu, thiết kế & kiến trúc, cài đặt/lập trình và kiểm thử/xác thực. Định giá hay tiếp thị thuộc kinh doanh, không thuộc quy trình kỹ thuật."),
    ("A", "Change management quản lý quy trình phê duyệt và triển khai thay đổi ở mức dự án/hệ thống; Version control quản lý lịch sử thay đổi mã nguồn theo từng phiên bản."),
    ("B", "Một thách thức xã hội lớn của Generative AI là thiếu tính minh bạch (hộp đen) trong cách mô hình đưa ra quyết định/kết quả, gây khó khăn cho việc giải trình và kiểm soát sai lệch."),
    ("A", "Mục đích chính của metrics trong QA là cung cấp số liệu định lượng khách quan để đo lường, theo dõi hiệu năng và chất lượng phần mềm. Metrics không thể thay thế kiểm thử hay tự động đảm bảo tuân thủ mọi chuẩn."),
    ("A", "Retrospective (họp cải tiến cuối Sprint) giúp nhóm nhìn lại vòng lặp vừa qua (điểm tốt, điểm cần cải thiện) để tối ưu quy trình làm việc cho các Sprint tiếp theo."),
    ("B", "Khi gom nhóm các chức năng liên quan thành Use Case, khái niệm nền tảng là xác định mục tiêu chung (common goals) mà tác nhân muốn đạt được với hệ thống."),
    ("A", "AI nâng cao hiệu quả ra quyết định và vận hành bằng cách phân tích lượng dữ liệu lớn để rút ra tri thức, xu hướng giúp hành động kịp thời. AI hỗ trợ con người chứ không xóa bỏ rủi ro hay thay thế toàn bộ quy trình."),
    ("B", "Ràng buộc (Constraints, ví dụ OCL `{...}`) trong Class diagram dùng để đặc tả các điều kiện và quy tắc nghiệp vụ mà lớp và mối quan hệ phải tuân thủ."),
    ("A", "Khi đánh giá hiệu quả prompt, yếu tố then chốt là độ rõ ràng và mức độ bám sát nhiệm vụ mục tiêu. Prompt ngắn bất chấp nội dung hay dùng từ phức tạp đều phản tác dụng."),
    ("A, B, C", "Ba cách hiệu quả giúp tìm và sửa lỗi là đặt breakpoint theo dõi thực thi, peer code review và ghi log theo dõi lỗi. Bỏ qua cảnh báo (D) và giảm comment (E) chỉ làm tăng bug ẩn."),
    ("A, B, C", "Đặc tả Use Case hoàn chỉnh cần: Actors (tác nhân), Preconditions (điều kiện tiên quyết) và Main success scenario (kịch bản thành công chính). Chi tiết code (D) và lược đồ CSDL (E) thuộc pha thiết kế/cài đặt."),
    ("A", "Theo ngân hàng câu hỏi SWE202c của học phần, chiến lược tồn kho hiệu quả nhất cho thuê phim theo mùa vụ là Just-In-Time (JIT) nhằm đáp ứng đúng thời điểm nhu cầu tăng mà giảm chi phí lưu kho."),
    ("A", "Trong UML Class diagram, Association Class được dùng để kết nối hai lớp và chứa các thuộc tính/phương thức riêng thuộc về chính mối liên kết đó (như đăng ký học giữa Student và Course)."),
    ("A, B, E", "Các kỹ thuật mô hình hóa yêu cầu chủ chốt gồm Use Case Modeling, Entity-Relationship Diagrams (ERD) và Class Diagrams. Refactoring và kiểm thử tự động thuộc giai đoạn lập trình/kiểm thử."),
    ("A, B", "Hai thành phần chính trong quy trình Code Review là tác giả đoạn mã (Code author) và các đồng nghiệp rà soát (Peer reviewers). Khách hàng ngoài, marketing hay PM không trực tiếp review code chi tiết."),
    ("A, B, E", "Prompt hiệu quả khi lập trình với GenAI: hướng dẫn rõ ràng/cụ thể, nêu đầy đủ ngữ cảnh & ràng buộc, và tinh chỉnh prompt lặp lại dựa trên kết quả AI trả về."),
    ("A", "Yêu cầu phi chức năng (NFR) tập trung vào các thuộc tính chất lượng có thể đo lường như chỉ số hiệu năng hệ thống (thời gian phản hồi, thông lượng), bảo mật, độ sẵn sàng."),
    ("C", "Thực hành tốt nhất để đánh giá tác động của rủi ro lên phạm vi dự án là tổ chức Risk Assessment Workshop cùng các bên liên quan để nhận diện và lượng hóa mức độ ảnh hưởng."),
    ("A", "Unit testing (kiểm thử đơn vị) tập trung kiểm tra từng thành phần/hàm/lớp riêng lẻ một cách cô lập để đảm bảo mỗi đơn vị hoạt động đúng logic."),
    ("A, B, C", "Biểu đồ máy trạng thái (State Machine Diagram) bắt buộc gồm: các trạng thái (States), chuyển đổi trạng thái (Transitions) và trạng thái đầu/cuối (Initial & Final states). Schema CSDL và UI không thuộc biểu đồ này."),
    ("A, B, C", "Các nguyên lý/thực hành cốt lõi trong Kỹ nghệ phần mềm gồm đóng gói (Encapsulation), phát triển lặp (Iterative development) và phân tích yêu cầu (Requirement analysis). D và E là lĩnh vực hoàn toàn khác."),
    ("A, B, E", "Kỹ thuật hiệu quả để đánh giá chiến lược triển khai phần mềm gồm tổ chức Code review, Pair programming và áp dụng Design patterns. Tài liệu lỗi thời và bỏ qua phản hồi nhóm đều gây hại."),
    ("A", "Kiểm thử hồi quy (Regression testing) nhằm xác minh rằng các thay đổi/sửa lỗi mới trong code không làm phát sinh lỗi hay phá vỡ các tính năng hiện có."),
    ("A", "Thiết lập tiêu chuẩn trong đảm bảo chất lượng (QA) giúp duy trì tính nhất quán và độ tin cậy của sản phẩm phần mềm. Tiêu chuẩn không thể loại bỏ hoàn toàn việc debug hay đảm bảo dự án chắc chắn thành công."),
    ("A", "Basis path testing (kiểm thử đường cơ sở) sử dụng đồ thị luồng điều khiển và độ phức tạp Cyclomatic để xác định tập các đường đi độc lập cần kiểm thử."),
    ("A, B, D", "Để hiểu và diễn giải đúng đặc tả Use Case cần nắm rõ yêu cầu hệ thống, hiểu luồng xử lý (flow logic) và nhận thức về tương tác của người dùng. Không yêu cầu biết ngôn ngữ lập trình hay kinh nghiệm debug.")
]

# Slides 102..151 (index 50..99 in slides_52_301.json): SWE202c - SP26 - RE (Q1..Q50)
sp26_re = [
    ("A", "Xác định các thành phần chính của kế hoạch dự án (lịch trình, ngân sách, nhân lực, rủi ro) nhằm tạo khung làm việc có cấu trúc cho việc lập lịch và phân bổ nguồn lực hợp lý."),
    ("A", "Phát hiện và sửa lỗi yêu cầu từ sớm giúp giảm mạnh chi phí sửa đổi tốn kém ở các giai đoạn thiết kế, lập trình hoặc sau khi bàn giao."),
    ("A, C, E", "Ba nguyên lý cốt lõi của tính module hóa (Modularity) là đóng gói (Encapsulation), giảm phụ thuộc (Decoupling) và tạo thành phần tái sử dụng (Reusable components)."),
    ("A", "Strategy Pattern đóng gói các thuật toán/hành vi thay đổi vào các lớp riêng cùng giao diện chung, giúp thay đổi hành vi linh hoạt ở runtime mà không làm ảnh hưởng code phía client."),
    ("A", "Mục tiêu chính của White box testing (kiểm thử hộp trắng) là kiểm tra logic, nhánh rẽ và cấu trúc mã nguồn bên trong chương trình."),
    ("A, B, C", "Các nguyên lý cốt lõi của Agile Manifesto gồm: hợp tác với khách hàng, sẵn sàng đáp ứng thay đổi và ưu tiên phần mềm chạy được (working software)."),
    ("A", "Trong chatbot dựa trên luật (rule-based), các lớp chính có nhiệm vụ tiếp nhận/xử lý đầu vào của người dùng và sinh phản hồi dựa trên tập luật định nghĩa sẵn."),
    ("A", "Trách nhiệm hàng đầu của Project Manager là điều phối công việc, lịch trình và các hoạt động giữa các thành viên để dự án đi đúng mục tiêu."),
    ("A", "Observer Pattern tách rời Subject và Observer bằng cách cung cấp một giao diện chuẩn để các Observer đăng ký/hủy đăng ký nhận thông báo từ Subject mà không phụ thuộc chặt vào lớp cụ thể."),
    ("A", "Unit testing tập trung kiểm tra từng thành phần (hàm, phương thức, lớp) độc lập nhằm phát hiện sớm lỗi logic ở cấp đơn vị."),
    ("A", "Multiplicity (bội số) trong UML Class diagram chỉ số lượng thực thể tối thiểu/tối đa của một lớp có thể liên kết với một thực thể của lớp khác (ví dụ 1, 0..1, 1..*)."),
    ("A, B, E", "Kiểm thử chấp nhận (Acceptance testing) cho hệ thống cửa hàng phim sử dụng xác thực theo user story, kiểm thử dựa trên kịch bản nghiệp vụ (scenario-based) và phiên lấy phản hồi của các bên liên quan."),
    ("A", "Trọng tâm thiết yếu của Code Review hiệu quả là đánh giá tính dễ đọc (readability), rõ ràng và khả năng bảo trì (maintainability) của mã nguồn chứ không chỉ soi lỗi cú pháp."),
    ("A, B, D", "Các thực hành chuẩn trong phân tích yêu cầu gồm phỏng vấn stakeholder để khai thác nhu cầu, vẽ biểu đồ Use Case và viết user story chi tiết."),
    ("A", "Proxy Pattern cung cấp một đối tượng đại diện/giữ chỗ (placeholder) để kiểm soát quyền truy cập vào đối tượng thật (thêm bảo mật, lazy loading, logging...)."),
    ("A, B, D", "Khi phân tích & thiết kế hệ thống cửa hàng phim cần chú trọng các yếu tố nghiệp vụ thực tế như phân khúc khách hàng, tốc độ quay vòng tồn kho (inventory turnover) và biến động nhu cầu theo mùa."),
    ("C", "Use Case Scenario mô tả từng chuỗi tương tác cụ thể nơi hệ thống phản hồi lại đầu vào của tác nhân và thay đổi trạng thái tương ứng."),
    ("A, B, C", "Ba vai trò đóng góp trực tiếp vào việc lập kế hoạch dự án chuẩn gồm Project Manager (lập lịch/nguồn lực), Business Analyst (phạm vi/yêu cầu) và QA (kế hoạch đảm bảo chất lượng)."),
    ("A", "Black box testing tập trung kiểm thử hành vi và chức năng hệ thống từ góc nhìn người dùng/đầu ra, phù hợp nhất để xác thực các yêu cầu nghiệp vụ."),
    ("B", "Ràng buộc (Constraints) trong UML Class diagram được thêm vào để đặc tả các điều kiện, bất biến và quy tắc hợp lệ cho các lớp và mối quan hệ giữa chúng."),
    ("D", "Hiểu biết về Kỹ nghệ phần mềm cung cấp một khung phương pháp bài bản để tổ chức, lập kế hoạch và thực thi các dự án phần mềm một cách hiệu quả, kiểm soát chất lượng và tiến độ."),
    ("A, B, D", "Một mô hình Use Case (Use-case model) gồm các thành phần cốt lõi: các Actor và tương tác, các kịch bản sử dụng hệ thống và ranh giới hệ thống (System boundaries)."),
    ("A", "Khác biệt chính: Generative AI tạo ra nội dung mới (văn bản, mã nguồn, ảnh), trong khi AI truyền thống chủ yếu tập trung vào phân loại, nhận dạng mẫu (pattern recognition) hoặc dự đoán trên dữ liệu sẵn có."),
    ("A, B, C", "Ba thành phần cốt lõi trong đặc tả Use Case (bài toán cửa hàng băng đĩa/phim) là Actors (tác nhân), Preconditions (điều kiện tiên quyết) và Main success scenario (kịch bản chính)."),
    ("A", "Phân tích dữ liệu (Data analytics) hỗ trợ ra quyết định bằng cách khai phá mẫu (patterns) và xu hướng từ dữ liệu lịch sử để đưa ra thông tin có thể hành động ngay (actionable insights)."),
    ("A, B", "Hai hoạt động cốt lõi trong pha Cài đặt (Implementation) là viết mã + tích hợp các thành phần (Coding & integration) và kiểm thử đơn vị/gỡ lỗi (Testing & debugging)."),
    ("A", "Tính trừu tượng (Abstraction) trong phân tích Use Case giúp đơn giản hóa hệ thống phức tạp bằng cách tập trung vào các nghiệp vụ/thao tác mức cao mà người dùng cần, bỏ qua chi tiết kỹ thuật bên dưới."),
    ("A", "Trọng tâm chính của Black box testing là đối chiếu đầu ra thực tế của hệ thống với kết quả kỳ vọng dựa trên đặc tả yêu cầu mà không quan tâm mã nguồn bên trong."),
    ("A", "Áp dụng kỹ năng giải quyết vấn đề trong dự án phần mềm trước hết đòi hỏi phải hiểu rõ bối cảnh, mục tiêu và các ràng buộc của bài toán trước khi chọn giải pháp."),
    ("C", "Trong kịch bản cửa hàng phim, State Machine Diagram giúp trực quan hóa rõ ràng vòng đời các trạng thái của đối tượng (ví dụ trạng thái đĩa phim/đơn thuê) và các sự kiện chuyển trạng thái."),
    ("A", "Thực hành tốt nhất trong Java để code sạch và dễ bảo trì là đặt tên biến, hàm, lớp có ý nghĩa rõ ràng, phản ánh đúng vai trò nghiệp vụ."),
    ("A", "ChatGPT hỗ trợ hiệu quả lập trình viên Java bằng cách giải thích các khái niệm lập trình phức tạp, gợi ý cấu trúc code và hỗ trợ tìm/gỡ lỗi (debugging)."),
    ("A, B, E", "Ba kỹ thuật phổ biến để phân tích chiến lược cài đặt: tổ chức Code review sessions, áp dụng Pair programming và sử dụng Design patterns phù hợp."),
    ("A", "Phân biệt liên kết tam phân (ternary) và nhị phân (binary) dựa vào số lượng lớp tham gia đồng thời vào mối liên kết đó (3 lớp so với 2 lớp)."),
    ("A", "Áp dụng tiêu chuẩn trong Software QA nhằm đảm bảo tính nhất quán (consistency) của quy trình và độ tin cậy (reliability) của sản phẩm phần mềm đầu ra."),
    ("A, B, E", "Ba biểu đồ UML mô tả hành vi động (dynamic behavior) của hệ thống là Sequence Diagram, Activity Diagram và State Machine Diagram (Class/Component là biểu đồ tĩnh)."),
    ("A", "Trình tự chuẩn của Basis Path Testing: (1) Vẽ đồ thị luồng điều khiển (Flow graph) -> (2) Tính độ phức tạp Cyclomatic để xác định số đường độc lập -> (3) Thiết kế và thực thi test case cho các đường đó."),
    ("A, B, D", "Các thành phần nền tảng của Software Project Plan gồm: tiến độ và các cột mốc (Timeline & milestones), ước lượng chi phí (Cost estimation) và chiến lược quản lý rủi ro (Risk management)."),
    ("A", "Vai trò chính của Change Management là điều phối, kiểm soát tác động và giúp quá trình chuyển đổi/cập nhật phần mềm diễn ra suôn sẻ, hạn chế gián đoạn."),
    ("A", "Cần phân biệt ternary và binary association để biểu diễn chính xác các mối quan hệ phức tạp có sự phụ thuộc đồng thời giữa từ ba thực thể trở lên (mà các liên kết đôi riêng lẻ không diễn đạt hết)."),
    ("A", "Change management tập trung vào quy trình quản lý, phê duyệt thay đổi ở cấp hệ thống/dự án; Version control tập trung theo dõi lịch sử chỉnh sửa mã nguồn và tệp tin."),
    ("A", "Mục đích chính của Proxy Pattern là kiểm soát quyền truy cập vào đối tượng đích thông qua đối tượng đại diện, đồng thời bổ sung các chức năng như bảo mật, bộ nhớ đệm hoặc ghi log."),
    ("A", "Tuân thủ quy định (Regulatory compliance) trong hệ thống AI đảm bảo hệ thống đáp ứng đúng các chuẩn mực pháp lý (quyền riêng tư, bản quyền) và nguyên tắc đạo đức."),
    ("D", "Extension points trong Use Case đánh dấu vị trí mà một Use Case khác có thể mở rộng (<<extend>>), tạo sự linh hoạt để bổ sung các luồng xử lý tùy chọn hoặc ngoại lệ."),
    ("A", "Đặc trưng cốt lõi của Unified Process (UP) là phát triển lặp và tăng trưởng (iterative and incremental), kết hợp định hướng kiến trúc và dẫn dắt bởi Use Case."),
    ("A, C, E", "Kế thừa/Tổng quát hóa (Generalization) trong hệ thống ngân hàng dùng cho: các loại tài khoản dùng chung thuộc tính cơ bản, phân hạng khách hàng chia sẻ quyền lợi chung và các loại khoản vay dùng chung logic tính lãi."),
    ("A", "Tính gắn kết cao (High cohesion) nghĩa là mọi thành phần trong lớp tập trung phục vụ một trách nhiệm duy nhất, giúp code dễ hiểu, dễ bảo trì và ít lỗi hơn."),
    ("A", "Mục tiêu thiết kế (Design goals) cho chất lượng phần mềm là các tiêu chí định hướng (như độ tin cậy, hiệu năng, bảo mật) nhằm tối ưu chất lượng kiến trúc hệ thống."),
    ("A", "Yếu tố quan trọng khi vận dụng kiến thức học phần vào thực tế là khả năng căn chỉnh (alignment) phương pháp và mô hình lý thuyết sao cho phù hợp với bối cảnh dự án thực tế."),
    ("A", "Lý do chính để sử dụng metrics là thu thập dữ liệu định lượng khách quan về hiệu năng, tiến độ và chất lượng phần mềm phục vụ đánh giá và cải tiến.")
]

assert len(su26_fe) == 50
assert len(sp26_re) == 50

b1 = []
for i, (ans, exp) in enumerate(su26_fe):
    b1.append({
        "op": "set-notes",
        "slide": slides[i]["objectId"],
        "text": f"Đáp án: {ans}\nGiải thích: {exp}"
    })

b2 = []
for i, (ans, exp) in enumerate(sp26_re):
    b2.append({
        "op": "set-notes",
        "slide": slides[50 + i]["objectId"],
        "text": f"Đáp án: {ans}\nGiải thích: {exp}"
    })

(base / "notes_52_101_explain.json").write_text(json.dumps(b1, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_102_151_explain.json").write_text(json.dumps(b2, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote notes_52_101_explain.json:", len(b1))
print("Wrote notes_102_151_explain.json:", len(b2))
