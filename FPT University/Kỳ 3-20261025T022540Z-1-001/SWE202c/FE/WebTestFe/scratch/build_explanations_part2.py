import json
import pathlib

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
slides = json.loads((base / "slides_52_301.json").read_text(encoding="utf-8"))

# Slides 152..201 (index 100..149 in slides_52_301.json): SWE202c - SP26 - FE (Q1..Q50)
sp26_fe = [
    ("A", "Yếu tố then chốt để thành công khi phát triển theo Use Case là có bản đặc tả rõ ràng, chi tiết để tất cả các bên liên quan (dev, tester, khách hàng) hiểu thống nhất."),
    ("A", "Bước quan trọng nhất để xác thực tính đầy đủ của yêu cầu là tổ chức rà soát yêu cầu kỹ lưỡng (thorough requirements review) nhằm phát hiện sớm phần thiếu sót hoặc mâu thuẫn."),
    ("A, B, D", "Khi triển khai AI cần cân nhắc 3 khía cạnh đạo đức lớn: thiên lệch trong thuật toán (bias), quyền riêng tư & bảo vệ dữ liệu cá nhân, và tác động thay thế việc làm/kinh tế."),
    ("A", "Tính module hóa giúp quản lý độ phức tạp bằng cách chia hệ thống lớn thành các thành phần nhỏ hơn, độc lập và dễ quản lý, kiểm thử, bảo trì từng phần."),
    ("A", "Thành phần của kế hoạch dự án chuyên mô tả dòng thời gian và các cột mốc bàn giao là Schedule Management Plan (Kế hoạch quản lý tiến độ)."),
    ("A", "Factory Pattern hỗ trợ nguyên lý Open/Closed (mở cho mở rộng, đóng cho sửa đổi): có thể thêm loại đối tượng mới qua lớp con/factory mới mà không phải sửa code hiện có."),
    ("A, B", "Hai khía cạnh quan trọng của quy trình QA là kiểm tra đánh giá định kỳ (Regular audits) để đảm bảo tuân thủ chuẩn và đào tạo nhân sự (Training programs) nâng cao năng lực chất lượng."),
    ("A", "Class Diagram là biểu đồ UML phù hợp nhất để mô hình hóa cấu trúc tĩnh của ứng dụng ngân hàng (các lớp tài khoản, khách hàng, giao dịch và mối quan hệ)."),
    ("A, B, C", "Singleton (nhóm Creational), Factory (nhóm Creational) và Decorator (nhóm Structural) là các Design Pattern kinh điển trong bộ Gang of Four (GoF)."),
    ("A", "Basis path testing (kiểm thử đường cơ sở) là kỹ thuật hộp trắng dùng đồ thị luồng điều khiển để xác định các đường đi độc lập tuyến tính cần kiểm thử."),
    ("A", "Mục tiêu chính của Black box testing là kiểm tra chức năng (đầu vào/đầu ra) của phần mềm theo đặc tả mà không cần xem xét mã nguồn bên trong."),
    ("A", "Mục đích chính của Acceptance testing (hệ thống cửa hàng phim) là xác nhận ứng dụng đáp ứng đúng các yêu cầu nghiệp vụ trước khi khách hàng nghiệm thu."),
    ("B", "Các kỹ thuật ước lượng (estimation) giúp dự đoán quy mô phần mềm, công sức cần thiết và thời gian thực hiện để lập kế hoạch thực tế."),
    ("A", "Mục tiêu của cuộc họp Retrospective trong Agile là nhìn lại các vòng lặp trước (những gì làm tốt và chưa tốt) để cải tiến quy trình cho Sprint tiếp theo."),
    ("B", "Để hiểu hành vi khách hàng trong hệ thống cửa hàng phim, phương pháp phân tích phù hợp là Customer segmentation analysis (phân khúc khách hàng theo thói quen, sở thích)."),
    ("B", "User story là mô tả ngắn gọn, đơn giản về một tính năng dưới góc nhìn và giá trị mang lại cho người dùng cuối (thường theo mẫu As a..., I want..., So that...)."),
    ("A", "Tiêu chuẩn (Standards) và chỉ số đo lường (Metrics) đóng góp vào QA bằng cách cung cấp chuẩn mực tham chiếu (benchmarks) và số liệu định lượng để đánh giá chất lượng."),
    ("A", "Multiplicity (bội số) thể hiện số lượng thực thể tham gia liên kết giữa các lớp; 'One to many' (1..*) là một ví dụ điển hình."),
    ("A", "Yếu tố phản ánh rõ nhất mức độ tác động (impact) của một rủi ro là những hệ quả tiềm tàng mà nó gây ra đối với các cột mốc (milestones) và mục tiêu dự án."),
    ("A, B, D", "Khi triển khai kiểm thử phần mềm hiệu quả cần: xác định mục tiêu kiểm thử rõ ràng, chọn công cụ kiểm thử phù hợp và rà soát kỹ các kịch bản/ca kiểm thử (test reviews)."),
    ("C", "Phương pháp tiếp cận bắt đầu từ thiết kế tổng thể cấp cao rồi mới phân rã dần xuống các module chi tiết là Top-down approach."),
    ("A, B, D", "Về Strategy Pattern: cho phép chọn/đổi thuật toán tại runtime, đóng gói các hành vi biến thiên vào lớp riêng và giữ thuật toán độc lập với mã nguồn phía client."),
    ("A, B, E", "Ba thành phần cấu thành chính của một lớp và sơ đồ lớp trong UML Class Diagram là Attributes (thuộc tính), Methods (phương thức) và Relationships (mối quan hệ)."),
    ("A", "Mục đích chính của Configuration Management là kiểm soát các thay đổi cấu hình/phiên bản để duy trì tính nhất quán về hiệu năng và chức năng của sản phẩm trên mọi môi trường."),
    ("A, B, D", "AI hỗ trợ quy trình lập trình Java qua: tự động gợi ý/tái cấu trúc code (refactoring), sinh Unit test và gợi ý code thông minh (intelligent code suggestions)."),
    ("A, B, C", "Mối quan hệ mở rộng (<<extend>>) trong Use Case thường được kích hoạt bởi 3 dạng điều kiện: theo điều kiện logic (condition-based), theo sự kiện (event-driven) hoặc xử lý ngoại lệ (exception-driven)."),
    ("A", "Ưu điểm lớn của phát triển tăng trưởng (Incremental development) là sớm bàn giao từng phần chức năng chạy được để nhận phản hồi thường xuyên và điều chỉnh kịp thời."),
    ("A", "Hoạt động thiết yếu trong phân tích yêu cầu là tương tác trực tiếp với người dùng cuối để khai thác và làm rõ yêu cầu chi tiết."),
    ("A, B, C", "Ba thành phần thiết yếu của một Use-case model gồm: Actors (tác nhân), Scenarios (các kịch bản sử dụng) và System boundaries (ranh giới hệ thống)."),
    ("A, B, C", "Ba nguyên lý cốt lõi khi thiết kế kiến trúc hệ thống là tính module hóa (Modularity), khả năng mở rộng (Scalability) và tính dễ bảo trì (Maintainability)."),
    ("A", "Abstraction trong phân tích Use Case là đơn giản hóa hệ thống phức tạp bằng cách chỉ giữ lại các tính năng và tương tác cốt lõi ở mức trừu tượng cần thiết."),
    ("A", "Hoạt động chính khi nắm bắt yêu cầu hệ thống (capturing system requirements) là xác định và mô tả rõ các tương tác giữa người dùng và hệ thống."),
    ("A, B, D", "Nâng cấp chatbot với Amazon Q Developer tận dụng các mô hình huấn luyện sẵn (pre-trained models), dịch vụ đám mây (cloud-based) và cơ chế học liên tục (continuous learning)."),
    ("A, C, E", "Ba chỉ số (metrics) đo lường chất lượng phần mềm: mật độ lỗi (Defect density), tần suất thay đổi mã (Code churn rate) và thời gian trung bình đến khi hỏng (MTTF)."),
    ("A", "Lợi ích chính của Factory Pattern là tăng khả năng tái sử dụng và giảm phụ thuộc bằng cách khởi tạo đối tượng thông qua factory mà không cần chỉ định chính xác tên lớp cụ thể ở phía client."),
    ("A", "Khi áp dụng chiến lược triển khai hệ thống, yếu tố trọng yếu là đảm bảo khả năng mở rộng (Scalability) để hệ thống xử lý tốt khi tải tăng cao."),
    ("A, B, D", "Để đánh giá mức độ hiệu quả của bộ test case cần: đo độ bao phủ code (code coverage), đối chiếu kết quả thực tế với kỳ vọng, và phân tích thời gian chạy/tài nguyên tiêu thụ."),
    ("A, B, C", "Biểu đồ máy trạng thái cho quy trình thanh toán (checkout) bắt buộc gồm: các trạng thái (States), chuyển đổi trạng thái (Transitions) và trạng thái khởi đầu (Initial State)."),
    ("A", "Khác biệt cơ bản: Testing (kiểm thử) nhằm phát hiện sự tồn tại của lỗi trong phần mềm; Debugging (gỡ lỗi) là quá trình tìm nguyên nhân gốc và sửa lỗi đó."),
    ("A, B, E", "Ba hành động hiệu quả khi xác thực yêu cầu (Requirements validation): rà soát chéo (Peer reviews), phân tích truy vết (Traceability analysis) và dùng công cụ kiểm tra tự động."),
    ("A", "Lập trình phòng thủ (Defensive programming) nhằm tăng độ tin cậy và an toàn cho phần mềm bằng cách kiểm tra, xử lý khéo léo các dữ liệu đầu vào bất ngờ hoặc sai định dạng."),
    ("A", "Amazon Q Developer hỗ trợ tạo tài liệu Java bằng cách phân tích ngữ nghĩa mã nguồn (code semantics) và tự động sinh mô tả/tài liệu tương ứng."),
    ("A, B, C", "Một cây quyết định (Decision tree) gồm 3 thành phần cấu trúc cơ bản: Nodes (nút quyết định/thuộc tính), Edges (cạnh/nhánh lựa chọn) và Leaves (nút lá kết quả)."),
    ("A, C, D", "Thực hành tốt khi dùng Version Control: commit thường xuyên kèm thông điệp rõ ràng, tách nhánh (branching) cho từng tính năng mới và kết hợp code review định kỳ."),
    ("A, C", "Khi kiểm thử vòng lặp (loop testing), cần chú ý điều kiện vào/thoát vòng lặp (entry/exit conditions) và việc khởi tạo biến điều khiển vòng lặp."),
    ("A, B, C", "Để vận dụng yêu cầu hiệu quả cho thành công dự án cần: sắp xếp mức độ ưu tiên (Prioritizing), đối chiếu với mục tiêu dự án (Validating) và theo dõi thay đổi (Tracking changes)."),
    ("A", "Biểu đồ UML hỗ trợ thiết kế hệ thống hiệu quả nhờ khả năng biểu diễn trực quan các thành phần hệ thống và mối quan hệ giữa chúng, giúp cả nhóm dễ hiểu và trao đổi."),
    ("A", "Scrum là một framework quản lý công việc theo phương pháp phát triển lặp và tăng trưởng (iterative progress) thông qua các Sprint ngắn."),
    ("A", "Trong mạng nơ-ron (Neural Network), vai trò chính của các tầng ẩn (hidden layers) là tiếp nhận đầu vào, thực hiện các phép biến đổi phi tuyến để trích xuất đặc trưng và truyền kết quả tới tầng đầu ra."),
    ("A, B, D", "Khi thu thập yêu cầu bằng Requirements Worksheet cần xem xét: nhu cầu và kỳ vọng của stakeholder, tuân thủ pháp lý/quy chuẩn và tính khả thi về mặt triển khai kỹ thuật.")
]

# Slides 202..251 (index 150..199 in slides_52_301.json): SWE201c - SU26 - RE (Q1..Q50)
swe201_re = [
    ("C", "Cold backup (dự phòng nguội) là chiến lược chuyển đổi (cutover) mà máy dự phòng đã sẵn sàng về mặt phần cứng nhưng chưa cài đặt/đồng bộ dữ liệu nóng, cần cài đặt toàn bộ khi kích hoạt."),
    ("A", "Tight common coupling (liên kết chung chặt) xảy ra khi hai module A và B cùng truy cập và phụ thuộc vào dữ liệu hoặc biến toàn cục (global data/variable)."),
    ("C", "Hai mức độ gắn kết mạnh nhất (Strong cohesion) trong thiết kế module là Object cohesion (gắn kết đối tượng) và Functional cohesion (gắn kết chức năng)."),
    ("A", "Điểm hiệu quả nổi bật của mô hình Waterfall là tài liệu đặc tả được lập đầy đủ, chặt chẽ ở từng giai đoạn trước khi chuyển sang giai đoạn sau."),
    ("B", "Kiến trúc Layered (phân tầng) phù hợp nhất cho hệ thống có tập khái niệm rất phức tạp được dùng chung rộng rãi qua nhiều nhóm chức năng, giúp tách biệt tầng nghiệp vụ và hạ tầng."),
    ("C", "'Dễ hiểu và dễ áp dụng' KHÔNG phải lợi ích của Unified Process (UP), vì UP có cấu trúc khá phức tạp với nhiều pha, luồng công việc và vai trò."),
    ("B", "'Mã hóa dữ liệu nhạy cảm bằng AES-256' là yêu cầu phi chức năng về bảo mật (Security NFR); các lựa chọn A, C, D là yêu cầu chức năng (reset mật khẩu, thêm user, xuất báo cáo)."),
    ("C", "Hai loại gắn kết mức trung bình (Medium cohesion) là Communicational cohesion (cùng thao tác trên một dữ liệu) và Sequential cohesion (đầu ra bước này là đầu vào bước kia)."),
    ("B", "User story 'Tôi muốn phần mềm dễ sử dụng' bị lỗi không thể kiểm thử được (not testable) vì 'dễ sử dụng' quá mơ hồ, không có tiêu chí đo lường cụ thể (chưa đạt chữ T trong INVEST)."),
    ("B", "Ba dạng liên kết chặt (Tight coupling) gồm Content coupling (can thiệp nội bộ module khác), Common coupling (dùng chung biến toàn cục) và External coupling (phụ thuộc định dạng ngoài)."),
    ("A", "Che giấu thuật toán sắp xếp bên trong hàm sort là ví dụ kinh điển của Information Hiding (che giấu thông tin cài đặt, chỉ lộ giao diện hàm)."),
    ("C", "Theo đáp án chuẩn của học phần SWE201c, để thực hiện kiểm thử bài bản cần có đầy đủ đầu vào (inputs), đầu ra kỳ vọng (expected output), bộ thẩm định đúng/sai (oracle) và đầu ra thực tế (actual output) để đối chiếu."),
    ("B", "Cohesion (tính gắn kết) đo lường mức độ các thành phần trong cùng một module phối hợp với nhau để thực hiện tốt một mục tiêu xác định duy nhất."),
    ("C", "Lean tăng năng suất bằng cách nhận diện và loại bỏ các hoạt động thừa/lãng phí (waste / useless activity) mà đội ngũ đang phải gánh."),
    ("D", "Trong Scrum, Product Owner là người chịu trách nhiệm sắp xếp thứ tự ưu tiên các hạng mục công việc trong Product Backlog để tối đa hóa giá trị sản phẩm."),
    ("C", "Trong chu trình Build–Measure–Learn của Lean Startup, bước Learn dùng dữ liệu đo được để kiểm chứng hoặc bác bỏ các giả thuyết kinh doanh ban đầu."),
    ("B", "Ba thành phần cốt lõi của User Story (3Cs) là Card, Conversation và Confirmation; 'Template' chỉ là khuôn mẫu viết gợi ý, không phải thành phần bắt buộc."),
    ("A", "Mô hình Sashimi (biến thể gối đầu của Waterfall) cho phép thiết kế khi một phần yêu cầu đã rõ và bắt đầu code phần đã thiết kế xong, rút ngắn thời gian khi yêu cầu đã biết rõ."),
    ("A", "Hoạt động trọng tâm trong buổi Sprint Planning là xác định năng lực thực hiện của nhóm (Capacity determination) để cam kết khối lượng công việc vừa sức cho Sprint."),
    ("A, C", "Phase gates / Stage gates giúp rà soát chất lượng cuối mỗi pha, từ đó cải thiện quản lý rủi ro (Improved risk management) và tăng cường kiểm soát dự án (Enhanced project control)."),
    ("B", "Phát biểu B sai: Hệ thống CI cảnh báo lỗi build/test và có thể chặn merge/từ chối commit vào nhánh chính chứ không đơn thuần bất lực với code lỗi."),
    ("A", "Mục đích của mô hình WRSPM (World, Requirement, Specification, Program, Machine) là đảm bảo bản đặc tả kỹ thuật (Specifications) thực sự thỏa mãn các yêu cầu đề ra (Requirements)."),
    ("C", "Nguyên lý 'Defer commitment' (trì hoãn cam kết) trong Lean có nghĩa là chỉ đưa ra quyết định cuối cùng khi đã thu thập đủ thông tin và cân nhắc các phương án thay thế."),
    ("B", "Tình huống B thể hiện đúng tư duy Agile (ưu tiên hợp tác và giá trị thực tế cho khách hàng hơn là bám cứng hợp đồng/đặc tả ban đầu khi tính năng làm người dùng khó dùng)."),
    ("C", "Mô hình Incremental (tăng trưởng) phù hợp nhất: yêu cầu rõ, công nghệ đã kiểm chứng nhưng cần ra mắt thị trường nhanh (time-to-market) theo từng phần chức năng."),
    ("D", "Mục đích chính của việc tính Velocity trong Agile là đo lượng công việc (story points) mà nhóm hoàn thành trung bình trong mỗi Sprint để dự báo kế hoạch các Sprint sau."),
    ("C", "Mô hình Incremental phát triển phần mềm từng bước, bổ sung dần các phần chức năng hoàn chỉnh cho tới khi hoàn thiện toàn bộ hệ thống."),
    ("B", "'Just enough, just in time' trong Agile Planning nghĩa là chỉ lập kế hoạch tổng thể ở mức cao cho các bản phát hành (release) và lập kế hoạch chi tiết cho công việc hằng ngày khi gần thực hiện."),
    ("C", "Theo tài liệu SWE201c, thời lượng khuyến nghị dành cho giai đoạn thu thập/phân tích yêu cầu thường vào khoảng 10% tổng thời gian dự án."),
    ("A", "Blue-Green Deployment duy trì hai môi trường giống hệt nhau (Blue và Green) rồi chuyển lưu lượng qua lại khi triển khai bản mới để giảm thiểu thời gian ngừng hệ thống (downtime)."),
    ("C", "Biểu đồ Burndown trong Sprint hiển thị khối lượng công việc còn lại (remaining work) theo thời gian qua từng ngày trong Sprint."),
    ("A", "Khái niệm 'Establish Pull' trong Lean nghĩa là chỉ tạo ra/làm công việc khi có nhu cầu thực tế từ khách hàng (hệ thống kéo), tránh sản xuất dư thừa."),
    ("A", "'Daily stand-up' thuộc thực hành phổ biến của Scrum, không phải một trong các thuộc tính cốt lõi định nghĩa phương pháp Kanban (WIP limit, Manage flow, Explicit policies...)."),
    ("E", "Cả 4 phát biểu A, B, C, D về Cohesion đều đúng (đo độ gắn kết trong module, mô tả một thực thể logic duy nhất, là thái độ thiết kế tốt và hướng tới high cohesion)."),
    ("C", "Cả hai điểm khác biệt A và B đều đúng: Subsystem có thể tự chứa logic nghiệp vụ độc lập và giao tiếp với subsystem khác, khác với module đơn lẻ."),
    ("A, B, C", "Ba chiến lược rút ngắn chu kỳ phát triển mà vẫn giữ chất lượng: tinh gọn luồng giao tiếp, dùng công cụ tự động hóa (CI/CD, test) và ưu tiên công việc hiệu quả."),
    ("C", "Daily Scrum là sự kiện đồng bộ ngắn kéo dài 15 phút mỗi ngày để nhóm phát triển kiểm tra tiến độ hướng tới Sprint Goal."),
    ("B", "Trong Observer Pattern, vai trò chính của thành phần Subject là quản lý danh sách đăng ký và thông báo (notify) cho các Observer mỗi khi trạng thái của nó thay đổi."),
    ("B", "Không nên dùng Unified Process cho các dự án rất nhỏ, đơn giản với bài toán và giải pháp đã rõ ràng, vì UP quá cồng kềnh và tốn chi phí quy trình."),
    ("B", "Sprint Burndown Chart là biểu đồ thể hiện xu hướng phần công việc còn lại (work remaining) theo thời gian trong suốt một Sprint."),
    ("B", "Nguyên lý Agile 'bàn giao phần mềm chạy được thường xuyên' nghĩa là nên phát hành thường xuyên ra một môi trường phù hợp (không nhất thiết lúc nào cũng là production) để thu thập phản hồi người dùng."),
    ("C", "Theo phân loại coupling của học phần SWE201c, khi các thành phần chỉ giao tiếp qua tham số hoặc truyền thông điệp không dùng chung dữ liệu toàn cục thì gọi là Loose message coupling (lỏng lẻo nhất)."),
    ("C", "Trong Scrum, Product Backlog được sắp xếp theo thứ tự ưu tiên: các hạng mục quan trọng nhất nằm ở trên cùng, ít quan trọng hơn nằm ở phía dưới."),
    ("C", "User requirement mô tả hệ thống cần làm gì (WHAT) bằng ngôn ngữ cho người dùng; System specification ràng buộc chi tiết cách hệ thống phải đáp ứng (HOW/constraints) cho đội kỹ thuật."),
    ("D", "Temporal cohesion (gắn kết theo thời gian) là khi các đoạn mã không liên quan về nghiệp vụ nhưng được gom lại vì cùng chạy tại một thời điểm (như lúc khởi tạo hệ thống)."),
    ("B", "Agile phù hợp nhất với các dự án có nhu cầu khách hàng thay đổi thường xuyên, đòi hỏi thích ứng linh hoạt và phản hồi nhanh."),
    ("B", "User story 'Tôi muốn phần mềm dễ sử dụng' vi phạm tính kiểm thử được (not testable) vì không đưa ra tiêu chí cụ thể để kiểm tra đạt hay chưa."),
    ("C", "Lean nâng cao năng suất nhờ loại bỏ tối đa các hoạt động không tạo giá trị / lãng phí mà nhân sự đang phải thực hiện."),
    ("C", "Coupling (độ ghép nối) đo mức độ phụ thuộc giữa các module — tức khi sửa một module thì các module khác phải sửa theo nhiều hay ít."),
    ("C", "Architecture (Kiến trúc phần mềm) chỉ cấu trúc tổng thể và tổ chức nền tảng của toàn bộ hệ thống phần mềm.")
]

# Slides 252..301 (index 200..249 in slides_52_301.json): SWE201c - SU26 - FE (Q1..Q50)
swe201_fe = [
    ("C", "Khi lập kế hoạch triển khai (deployment/cutover), khía cạnh quan trọng cần chuẩn bị là các bước cài đặt dự kiến (planned steps for installation) để quá trình chuyển đổi diễn ra an toàn."),
    ("D", "Khi nhóm XP gặp một user story chưa đủ thông tin kỹ thuật để ước lượng, nhóm tạo một Spike story (nhiệm vụ nghiên cứu ngắn có giới hạn thời gian) để tìm hiểu rõ hơn."),
    ("A", "Khác biệt chính: Throw-away prototyping bắt đầu từ các yêu cầu chưa hiểu rõ để khám phá và bỏ bản mẫu đi sau đó; Exploratory development bắt đầu khi yêu cầu đã hiểu rõ và phát triển dần thành sản phẩm thật."),
    ("A", "Hoạt động chính trong Sprint Planning là xác định năng lực làm việc của nhóm (Capacity determination) để chọn lượng công việc phù hợp cho Sprint."),
    ("C", "Bước đầu tiên trong mỗi vòng xoắn của mô hình Spiral là xác định mục tiêu, các phương án thay thế và ràng buộc (Determine objectives)."),
    ("A", "Lỗi tiềm ẩn sẽ không bị phát hiện trong kiểm thử/vận hành nếu thành phần (component) chứa lỗi đó chưa bao giờ được thực thi/sử dụng."),
    ("D", "Để bàn giao nhanh mà không đánh đổi chất lượng, nguyên lý Lean/Kanban khuyến nghị giảm số lượng công việc đang làm dở dang (Minimize WIP - work in-process) để tăng tốc độ hoàn thành."),
    ("A, C, D", "Phân tích tĩnh mã nguồn (Static analysis) phát hiện tốt các lỗi cấu trúc như biến không dùng (unused variables), mã trùng lặp (duplicated code) và rò rỉ bộ nhớ (memory leaks)."),
    ("B", "Cải tiến chính của V-Model so với Waterfall là nhấn mạnh việc lập kế hoạch và chuẩn bị kiểm thử song song với các pha phát triển tương ứng ngay từ đầu."),
    ("C", "Khái niệm MVP (Minimum Viable Product - sản phẩm khả dụng tối thiểu) gắn liền với phương pháp Lean Startup để thử nghiệm ý tưởng với chi phí thấp nhất."),
    ("B", "Mục đích chính của Burndown chart là trực quan hóa khối lượng công việc còn lại theo thời gian trong một Sprint để nhóm theo dõi tiến độ."),
    ("D", "Trong mô hình chữ V (V-model), nhánh bên trái là đặc tả/thiết kế, còn nhánh bên phải tập trung vào các cấp độ kiểm thử và xác thực hệ thống (test & validation)."),
    ("C", "Product Backlog chứa toàn bộ danh sách yêu cầu của sản phẩm, còn Sprint Backlog là tập con được chọn từ Product Backlog để thực hiện trong một Sprint cụ thể."),
    ("A", "Kỹ thuật ước lượng mà mỗi thành viên tự ước lượng kín rồi mở thẻ cùng lúc và thảo luận để đạt đồng thuận là Planning Poker."),
    ("A, B, C", "Thực hành 'Whole Team' trong XP nhấn mạnh: cả nhóm cùng làm việc vì cam kết chung, hội tụ đủ mọi kỹ năng cần thiết trong nhóm và làm việc nhiệt huyết, gắn kết."),
    ("B", "Giá trị Agile 'Working software over comprehensive documentation' không có nghĩa là bỏ tài liệu, mà là chỉ tạo tài liệu khi nó thực sự mang lại giá trị."),
    ("B", "Theo đáp án chuẩn của học phần SWE201c (SU26-FE), pha Elaboration của Unified Process chú trọng thu thập/hoàn thiện yêu cầu chi tiết (Requirements Gathering) cùng với ổn định kiến trúc."),
    ("B", "'Hệ thống phải phản hồi trong vòng 2 giây' là ví dụ kinh điển của yêu cầu phi chức năng (NFR về hiệu năng); các câu A, C, D mô tả chức năng nghiệp vụ."),
    ("A", "'Phần mềm được người dùng đón nhận và sử dụng tốt' phản ánh Validation (xây đúng sản phẩm khách hàng cần), khác với Verification (kiểm tra đúng đặc tả kỹ thuật)."),
    ("A", "Agile ưu tiên ước lượng tương đối (Relative sizing như Story Points) thay vì ước lượng tuyệt đối theo giờ vì con người so sánh độ lớn tương đối giữa các task chính xác hơn."),
    ("A", "Cohesion mô tả mức độ các thành phần bên trong một module gắn kết và phối hợp ăn khớp với nhau như thế nào."),
    ("A", "Mục đích của mô hình WRSPM là đảm bảo bản đặc tả (Specifications) đáp ứng đúng các yêu cầu (Requirements) trong ngữ cảnh thế giới thực (World)."),
    ("C", "Hai loại gắn kết mạnh (Strong cohesion) trong thiết kế phần mềm là Object cohesion và Functional cohesion."),
    ("B", "Innovation accounting (kế toán đổi mới) là khái niệm trong Lean Startup dùng để đo lường tiến độ thông qua các cột mốc học hỏi đã kiểm chứng (validated learning) thay vì doanh thu ảo."),
    ("B", "Warm standby (dự phòng ấm) là chiến lược cutover mà máy dự phòng đã chạy sẵn, đồng bộ định kỳ và sẵn sàng cài đặt/chuyển tiếp nhanh khi cần."),
    ("C", "Hệ thống ngân hàng trực tuyến (nhiều máy khách truy cập qua web/app tới máy chủ trung tâm xử lý giao dịch) được mô hình hóa tốt nhất bằng mô hình Client-Server."),
    ("D", "Một Design Pattern chuẩn (theo GoF) mô tả đầy đủ các yếu tố như Tên mẫu (Pattern name), Bài toán (Problem), Giải pháp (Solution) và Hệ quả (Consequences) -> chọn All of the others."),
    ("B", "WRSPM là viết tắt của 5 yếu tố: World (thế giới thực), Requirement (yêu cầu), Specification (đặc tả), Program (chương trình) và Machine (máy thực thi)."),
    ("A", "Giai đoạn 'Define' trong Design Thinking tập trung tổng hợp thông tin sau bước Empathize để phát biểu rõ ràng vấn đề cốt lõi cần giải quyết (Articulating the problem)."),
    ("D", "'Không phù hợp cho các dự án lớn' KHÔNG phải hạn chế của Waterfall (thực tế Waterfall lại hay được dùng cho dự án lớn, yêu cầu ổn định; hạn chế của nó là thiếu linh hoạt với thay đổi)."),
    ("B", "Giảm thiểu tác dụng phụ (side effects) trong phương thức giúp hành vi hàm dễ dự đoán, giảm gánh nặng nhận thức (cognitive load) cho lập trình viên và hạn chế lỗi phát sinh ngoài ý muốn."),
    ("C", "Thách thức lớn khi áp dụng Agile so với mô hình dự đoán (Waterfall) là đòi hỏi sự phối hợp và tham gia liên tục từ phía các bên liên quan (stakeholder collaboration)."),
    ("B", "Chu trình lặp trong Lean Startup diễn ra theo thứ tự Build -> Measure -> Learn, nên bước đầu tiên là Build (xây dựng MVP/thử nghiệm)."),
    ("B", "Theo ngữ cảnh câu hỏi SWE201c (SU26-FE), Reliability (độ tin cậy) là thuộc tính trọng tâm định nghĩa chất lượng phần mềm trong các lựa chọn đưa ra."),
    ("C", "Ba mức độ liên kết lỏng (Loose coupling) gồm: Data coupling (truyền dữ liệu đơn giản), Message coupling (truyền thông điệp) và No coupling (không phụ thuộc trực tiếp)."),
    ("A", "Trong Agile, chất lượng phần mềm cao được đảm bảo nhờ bộ ba thực hành kỹ thuật: Code reviews, Tích hợp liên tục (CI) và Kiểm thử tự động (Automated Testing)."),
    ("C", "Hàm gom nhóm chỉ vì chạy cùng thời điểm ('Functionality which occurs around the same time' -> Temporal cohesion) thường kém gắn kết logic và ít được mong muốn hơn Object/Functional cohesion."),
    ("A", "Pair Programming (Lập trình cặp) là thực hành đặc trưng của XP trong đó hai lập trình viên cùng viết code chung trên một máy (một người gõ - driver, một người rà soát - navigator)."),
    ("A", "Phát biểu A sai: Trong Observer Pattern, Subject hoàn toàn có thể truyền tham chiếu của chính nó (this/self) cho Observer khi gọi update (mô hình Pull) mà không phải cấm kỵ."),
    ("A, B, C", "Các bước chính trong mỗi chu kỳ Spiral Model gồm: xác định mục tiêu/phương án (Define objectives/alternatives), đánh giá phương án & rủi ro (Evaluate risks) và phát triển/kiểm thử nguyên mẫu (Develop & test prototype)."),
    ("B", "Nguyên lý Agile 'bàn giao phần mềm chạy được thường xuyên' nhấn mạnh phát hành thường xuyên ra môi trường phù hợp để lấy phản hồi từ người dùng/khách hàng."),
    ("C", "Waterfall, V-model và Sashimi đều là mô hình tuần tự dựa trên yêu cầu rõ từ đầu nên KHÔNG phù hợp cho startup triển khai ý tưởng hoàn toàn mới ra thị trường (nơi yêu cầu thay đổi liên tục)."),
    ("A", "Ưu điểm hiệu quả của mô hình Waterfall là tài liệu hóa đầy đủ ở mỗi giai đoạn, giúp kiểm soát bàn giao rõ ràng."),
    ("A", "'Người dùng phải đăng nhập được bằng tên đăng nhập và mật khẩu' mô tả một chức năng cụ thể của hệ thống (Functional requirement)."),
    ("C", "Lợi ích cốt lõi của Agile là khả năng quản lý và thích ứng linh hoạt khi mức độ ưu tiên của khách hàng thay đổi giữa chừng."),
    ("B", "Trì hoãn kiểm soát chất lượng (QA/testing) tới giai đoạn cuối làm lỗi tích tụ lâu ngày, dẫn đến chi phí làm lại (rework) và nợ kỹ thuật (technical debt) tăng vọt."),
    ("A", "Nguyên lý 'Phần mềm chạy được là thước đo chính của tiến độ' thể hiện ở việc đã bàn giao được 5/10 tính năng chạy thực tế thay vì chỉ tính % tài liệu hay kế hoạch."),
    ("B", "Mức độ mà các phần tử bên trong một module thuộc về nhau (phục vụ chung mục tiêu) được gọi là Cohesion (tính gắn kết)."),
    ("B", "Cách tiếp cận của Scrum với tài liệu là chỉ viết những tài liệu thật sự cần thiết để hỗ trợ phát triển và sử dụng sản phẩm, tránh viết tài liệu hình thức dư thừa."),
    ("A", "Đáp án chính xác nhất: Cohesion mô tả mức độ gắn kết và ăn khớp giữa các thành phần bên trong một module.")
]

assert len(sp26_fe) == 50
assert len(swe201_re) == 50
assert len(swe201_fe) == 50

b3, b4, b5 = [], [], []
for i, (ans, exp) in enumerate(sp26_fe):
    b3.append({
        "op": "set-notes",
        "slide": slides[100 + i]["objectId"],
        "text": f"Đáp án: {ans}\nGiải thích: {exp}"
    })

for i, (ans, exp) in enumerate(swe201_re):
    b4.append({
        "op": "set-notes",
        "slide": slides[150 + i]["objectId"],
        "text": f"Đáp án: {ans}\nGiải thích: {exp}"
    })

for i, (ans, exp) in enumerate(swe201_fe):
    b5.append({
        "op": "set-notes",
        "slide": slides[200 + i]["objectId"],
        "text": f"Đáp án: {ans}\nGiải thích: {exp}"
    })

(base / "notes_152_201_explain.json").write_text(json.dumps(b3, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_202_251_explain.json").write_text(json.dumps(b4, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "notes_252_301_explain.json").write_text(json.dumps(b5, ensure_ascii=False, indent=2), encoding="utf-8")

all_notes = []
all_notes.extend(json.loads((base / "notes_52_101_explain.json").read_text(encoding="utf-8")))
all_notes.extend(json.loads((base / "notes_102_151_explain.json").read_text(encoding="utf-8")))
all_notes.extend(b3)
all_notes.extend(b4)
all_notes.extend(b5)
(base / "notes_52_301_explain.json").write_text(json.dumps(all_notes, ensure_ascii=False, indent=2), encoding="utf-8")

print("Wrote notes_152_201_explain.json:", len(b3))
print("Wrote notes_202_251_explain.json:", len(b4))
print("Wrote notes_252_301_explain.json:", len(b5))
print("Total combined notes_52_301_explain.json:", len(all_notes))
