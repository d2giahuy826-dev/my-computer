# 4. Use case & Các loại sơ đồ UML

## 4.1 Use case, Actor, Extension & Đặc tả

- **Xác định và mô tả Actor:** Use case diagram (SU26-FE Q8 — **C**).
- **Nhóm các chức năng liên quan thành Use case:** Identifying common goals (SU26-FE Q30 — **B**).
- **Thành phần của Use-case model** (SP26-RE Q22 — **A, B, D**; SP26-FE Q29 — **A, B, C**): Actors, Scenarios, System boundaries.
- **Thành phần đặc tả Use case:** Actors, Preconditions, Main success scenario (SU26-FE Q35, SP26-RE Q24 — **A, B, C**).
- **Preconditions & Postconditions** (SU26-RE Q47 — **D**): trạng thái ban đầu và kết quả mong đợi.
- **Extension points** (SU26-RE Q38, SP26-RE Q44 — **D**): cho phép linh hoạt bằng các nhánh tùy chọn.
- **Các điều kiện gây ra mở rộng (`<<extend>>`) trong Use case** (SP26-FE Q26 — **A, B, C**): **Condition-based**, **Event-driven**, **Exception-driven**.
- **Use Case Scenario** (SP26-RE Q17 — **C**): kịch bản hệ thống phản hồi đầu vào và thay đổi trạng thái.
- **Trừu tượng hóa (Abstraction):** đơn giản hóa hệ thống bằng cách tập trung vào thao tác/tính năng cốt lõi mức cao (SU26-RE Q32, SP26-RE Q27, SP26-FE Q31 — **A**).

## 4.2 Các loại sơ đồ UML & Vai trò tổng quan

- **Cách UML hỗ trợ thiết kế hệ thống** (SP26-FE Q47 — **A**): biểu diễn trực quan các thành phần và mối quan hệ (*Visually representing components and relationships*).
- **Sơ đồ UML cốt lõi:** Class, Sequence, Use case (SU26-FE Q22 — **A, B, D**).
- **Sơ đồ UML hành vi động:** Sequence, Activity, State machine (SP26-RE Q36 — **A, B, E**).
- **State machine diagram:** gồm States, Transitions, Initial/Final states (SU26-FE Q44, SP26-FE Q38 — **A, B, C**); trực quan hóa trạng thái và chuyển đổi trạng thái (SP26-RE Q30 — **C**).

## 4.3 UML Class Diagram & Domain Model

- **Class Diagram** cho cấu trúc ứng dụng ngân hàng (SU26-RE Q12, SP26-FE Q8 — **A**).
- **Thành phần của UML Class Diagram** (SP26-FE Q23 — **A, B, E**): **Attributes**, **Methods**, **Relationships**.
- **Multiplicity:** *One to many* (SU26-RE Q6, SP26-RE Q11, SP26-FE Q18 — **A**).
- **Generalization (Kế thừa):** đường nét liền, tam giác rỗng (**C**, SU26-RE Q24); dùng trong ngân hàng cho tài khoản có thuộc tính chung, trạng thái khách hàng có quyền lợi chung, khoản vay chung cách tính lãi (SP26-RE Q46 — **A, C, E**).
- **Ternary vs Binary associations:** phân biệt theo số lượng lớp tham gia liên kết (SU26-FE Q21, SP26-RE Q34, Q40 — **A**).
- **Association class:** kết nối hai lớp bằng một lớp liên kết (SU26-FE Q37 — **A**).
- **Constraints trong Class diagram:** chỉ định điều kiện và quy tắc cho lớp và quan hệ (SU26-FE Q32, SP26-RE Q20 — **B**).

> **Mẹo nhớ nhanh:** Nhóm ngoại lệ cần thuộc trong Tab 4: **SU26-FE Q8 = C**, **SU26-FE Q30 = B**, **SU26-FE Q32 / SP26-RE Q20 = B**, **SU26-RE Q24 = C**, **SU26-RE Q38 / SP26-RE Q44 = D**, **SU26-RE Q47 = D**, **SP26-RE Q17 = C**, **SP26-RE Q30 = C**.
