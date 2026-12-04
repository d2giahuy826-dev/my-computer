# 9. Chất lượng mã nguồn

## 9.1 Refactoring

Cải thiện cấu trúc bên trong của mã mà **không đổi hành vi bên ngoài**. Các kỹ thuật phổ biến: **Extract Method, Rename Variable, Remove Duplicated Code**. Tăng độ sâu thụt lề hay làm rối mã (obfuscate) làm mã khó đọc hơn, ngược mục đích.

## 9.2 Lập trình phòng thủ (defensive programming)

Giả định rằng đầu vào và môi trường có thể sai, nên mã tự bảo vệ: **kiểm tra dữ liệu đầu vào (input validation), xử lý lỗi (error handling), dùng assertion**. Làm rối mã và tối ưu thời gian chạy không phải chiến lược phòng thủ.

## 9.3 Các thước đo chất lượng phần mềm

| Metric | Ý nghĩa |
| :--- | :--- |
| **Defect density** | Số lỗi trên đơn vị kích thước mã (thường trên KLOC) |
| **Code churn** | Tỷ lệ mã bị thêm/sửa/xóa theo thời gian; churn cao có thể báo hiệu bất ổn |
| **Mean time to failure** | Thời gian trung bình giữa các lần hỏng, đo độ tin cậy |
| Không phải metric chất lượng | Tăng thị phần, chỉ số hài lòng nhân viên (là chỉ số kinh doanh/nhân sự) |

## 9.4 Thực hành quản lý hệ thống lớn

**Tính mô-đun (modularity), quản lý phiên bản, tích hợp liên tục.** Bỏ qua tài liệu thiết kế hay kiểm thử tùy tiện làm hệ thống khó kiểm soát.

## 9.5 Cân nhắc khi triển khai thực tế

Cần đảm bảo **khả năng mở rộng (scalability)** để chịu tải tăng. Chỉ chú trọng thẩm mỹ mã, tránh mọi thư viện bên thứ ba, hoặc rút ngắn thời gian bằng mọi giá đều là cách làm sai.

> **Liên hệ đề thi**
> Câu 21, 28, 31, 33, 50.
