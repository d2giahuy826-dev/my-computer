# 6. Domain model và UML class diagram

## 6.1 Xây dựng domain model

Gồm ba việc: **xác định thực thể chính**, thiết lập quan hệ giữa các thực thể và định nghĩa thuộc tính cho mỗi thực thể. Domain model không tập trung vào giao diện và không được bỏ qua quy tắc nghiệp vụ.

## 6.2 Quản lý thuộc tính trong class diagram

Thuộc tính cần **phù hợp với mục đích của lớp**, có kiểu dữ liệu thích hợp và **nhất quán với domain model**. Thứ tự chữ cái và độ dài tên không phải tiêu chí quan trọng.

## 6.3 Chọn loại sơ đồ UML

| Sơ đồ | Mô tả | Loại |
| :--- | :--- | :--- |
| **Class diagram** | Các lớp và quan hệ giữa chúng (ví dụ chủ tài khoản, tài khoản, giao dịch) | Cấu trúc tĩnh |
| Sequence diagram | Thứ tự thông điệp giữa các đối tượng theo thời gian | Hành vi |
| Activity diagram | Luồng hoạt động, quy trình | Hành vi |
| State diagram | Các trạng thái của một đối tượng và chuyển trạng thái | Hành vi |

## 6.4 Ký hiệu quan hệ trong class diagram

| Quan hệ | Ký hiệu |
| :--- | :--- |
| Association | Đường nét liền |
| **Generalization (kế thừa)** | Đường nét liền, đầu mũi tên là **tam giác rỗng** hướng về lớp cha |
| Aggregation | Đường nét liền, hình thoi **rỗng** ở phía toàn thể |
| Composition | Đường nét liền, hình thoi **đặc** ở phía toàn thể |
| Dependency | Đường nét đứt, mũi tên mở |
| Realization (cài đặt interface) | Đường nét đứt, tam giác rỗng |

## 6.5 Multiplicity (bội số)

Multiplicity cho biết số đối tượng tham gia một quan hệ, ví dụ **1, 0..1, 0..\*, 1..\***. "One to many" là một ví dụ. Cần phân biệt: *Private* là mức truy cập, *Abstract* là đặc tính của lớp, *extends* là kế thừa.

> **Liên hệ đề thi**
> Câu 1, 6, 12, 24, 27.
