# 7. Design pattern và nguyên lý thiết kế

Design pattern là lời giải đã được kiểm chứng cho các vấn đề thiết kế lặp lại. Chia thành ba nhóm: khởi tạo (creational), cấu trúc (structural) và hành vi (behavioral).

## 7.1 Các pattern xuất hiện trong đề

| Pattern | Nhóm | Ý chính |
| :--- | :--- | :--- |
| **Singleton** | Creational | Chỉ có một thể hiện của lớp và có điểm truy cập toàn cục |
| **Factory** | Creational | Tạo đối tượng mà không chỉ định lớp cụ thể; hỗ trợ nguyên lý Open-Closed (thêm loại mới không phải sửa code phía dùng) |
| **Strategy** | Behavioral | Đóng gói các thuật toán thành lớp hoán đổi được; hợp khi có nhiều cách cài đặt cho cùng việc |
| **Observer** | Behavioral | Đối tượng được thông báo khi đối tượng khác thay đổi; đăng ký/hủy đăng ký động; liên kết lỏng; dùng cho hệ thống sự kiện phân tán, không chỉ GUI |
| **Mediator** | Behavioral | Tập trung hóa giao tiếp giữa các thành phần qua đối tượng trung gian, giảm phụ thuộc trực tiếp |
| **Decorator** | Structural | Thêm chức năng cho đối tượng một cách linh hoạt mà không sửa lớp gốc |
| **Bridge** | Structural | Tách giao diện (abstraction) khỏi cài đặt (implementation) |

## 7.2 Nguyên lý Open-Closed

Thực thể phần mềm nên **mở cho mở rộng nhưng đóng với sửa đổi**. Thay vì sửa mã đang chạy tốt, ta thêm lớp mới. Đây là chữ O trong SOLID (Single responsibility, Open-closed, Liskov substitution, Interface segregation, Dependency inversion).

> **Mẹo nhớ**
> Khi đề mô tả: "một instance" → Singleton; "hoán đổi thuật toán" → Strategy; "thông báo khi thay đổi" → Observer; "trung gian giao tiếp" → Mediator; "tạo đối tượng không nêu lớp cụ thể" → Factory; "thêm chức năng động" → Decorator; "tách interface và implementation" → Bridge.

> **Liên hệ đề thi**
> Câu 10, 14, 26, 39. Lưu ý Câu 10: Observer hướng tới liên kết **lỏng**, nên ý "phải liên kết chặt" là sai.
