# 4. Use case & Các loại sơ đồ UML

## 4.1 Use case, Actor & Đặc tả Use case

- **Yếu tố then chốt để xác định và mô tả Actor trong hệ thống** (Slide 58): **Use case diagram** (đáp án **C**).
- **Khái niệm cốt lõi khi nhóm các chức năng liên quan để tạo use case hoàn chỉnh** (Slide 80): **Identifying common goals** (xác định mục tiêu chung — đáp án **B**).
- **Thành phần chính của đặc tả Use case (Use case specification)** (Slide 85, 124): **Actors**, **Preconditions**, **Main success scenario** *(loại: code implementation details, database schema)*.
- **Preconditions & Postconditions** (Slide 47): xác lập **trạng thái ban đầu và kết quả mong đợi** của use case (đáp án **D**).
- **Extension points** (Slide 38, 144): cho phép linh hoạt bằng cách cung cấp **các nhánh tùy chọn** (*optional paths*) trong use case (đáp án **D**).
- **Use case scenario** (Slide 117): kịch bản mô tả hệ thống phản hồi đầu vào và thay đổi trạng thái (đáp án **C**).
- **Thành phần cần thiết để đọc hiểu đặc tả chi tiết use case** (Slide 100): hiểu yêu cầu hệ thống (*Understanding system requirements*), hiểu logic luồng (*Comprehension of flow logic*), nhận thức tương tác người dùng (*Awareness of user interactions*) → **A, B, D**.
- **Trừu tượng hóa (Abstraction) trong phân tích use case** (Slide 32, 127): đơn giản hóa hệ thống phức tạp bằng cách tập trung vào các thao tác mức cao.

## 4.2 Domain model & Sơ đồ UML (Tổng quan & Hành vi động)

- **Xây dựng Domain model** (Slide 27): xác định thực thể chính, thiết lập quan hệ giữa thực thể, định nghĩa thuộc tính cho mỗi thực thể.
- **Các sơ đồ UML cốt lõi trong mô hình hóa phần mềm** (Slide 72): **Class diagrams**, **Sequence diagrams**, **Use case diagrams** *(loại: Gantt charts, Flowcharts)*.
- **Khi nào cần áp dụng UML modeling** (Slide 74): thiết kế ứng dụng mới, tái kỹ nghệ hệ thống cũ (*re-engineering*), truyền đạt kiến trúc phức tạp (*communicating complex architecture*) → **A, B, C** *(loại: viết user manual, phân tích thị trường)*.
- **Sơ đồ UML mô tả hành vi động (Dynamic behavior)** (Slide 136): **Sequence diagram**, **Activity diagram**, **State machine diagram** → **A, B, E**.
- **State machine diagram** (Slide 94, 130):
  - Thành phần thiết yếu (Slide 94): **States** (trạng thái), **Transitions** (chuyển trạng thái), **Initial and final states** (trạng thái đầu và cuối) → **A, B, C**.
  - Giá trị trong kịch bản movie shop (Slide 130): **trực quan hóa rõ ràng các trạng thái và chuyển đổi trạng thái của hệ thống** (đáp án **C**).

## 4.3 UML Class Diagram: Thuộc tính, Quan hệ, Ràng buộc & Kế thừa

- **Quản lý thuộc tính (Attributes)** (Slide 1): phù hợp mục đích lớp, kiểu dữ liệu thích hợp, nhất quán với domain model → **A, C, D**.
- **Sơ đồ cấu trúc hệ thống ngân hàng** (Slide 12): **Class Diagram** (mô tả chủ tài khoản, tài khoản, giao dịch).
- **Multiplicity (Bội số)** (Slide 6, 111): mô tả số lượng thể hiện của một lớp có thể liên kết với một thể hiện lớp khác (ví dụ *One to many*).
- **Generalization (Kế thừa):**
  - Ký hiệu trong Class diagram (Slide 24): **Solid line with hollow arrowhead** (đường nét liền, mũi tên tam giác rỗng — đáp án **C**).
  - Ứng dụng trong hệ thống ngân hàng (Slide 146): các loại tài khoản có thuộc tính chung, trạng thái khách hàng có quyền lợi chung, các loại khoản vay dùng chung cách tính lãi → **A, C, E**.
- **Phân biệt Ternary vs Binary associations** (Slide 71, 134, 140): phân biệt dựa trên **số lượng lớp tham gia vào liên kết** (*number of classes involved*), nhằm biểu diễn chính xác các quan hệ phức tạp.
- **Association class** (Slide 87): triển khai mô hình quan hệ sinh viên–môn học bằng cách **kết nối hai lớp bằng một lớp liên kết** (*connecting two classes with an association class*).
- **Mục đích của Constraints (Ràng buộc) trong Class diagram** (Slide 82, 120): **chỉ định điều kiện và quy tắc cho các lớp và quan hệ** (*Specify conditions and rules for classes and relationships* — đáp án **B**).

> **Liên hệ Slide (1–150):** Slide 1, 6, 12, 24, 27, 32, 38, 47, 58, 71, 72, 74, 80, 82, 85, 87, 94, 100, 111, 117, 120, 124, 127, 130, 134, 136, 140, 144, 146.

> **Mẹo nhớ nhanh:** Nhóm Use case & UML có rất nhiều câu **không phải A** cần thuộc lòng:
> - **Use case diagram** (Slide 58) = **C** | **Use Case Scenario** (Slide 117) = **C** | **Common goals** (Slide 80) = **B**
> - **Pre/Postconditions** (Slide 47) = **D** | **Extension points** (Slide 38, 144) = **D**
> - **Generalization** (Slide 24) = **C** | **Constraints** (Slide 82, 120) = **B** | **State machine** (Slide 130) = **C**
