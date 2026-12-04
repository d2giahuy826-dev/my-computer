# 5. Use case

Use case mô tả cách một tác nhân (actor) tương tác với hệ thống để đạt một mục tiêu. Use case diagram cho cái nhìn tổng quan; phần đặc tả văn bản mới chứa chi tiết.

## 5.1 Các thành phần của một đặc tả use case

| Thành phần | Ý nghĩa |
| :--- | :--- |
| Precondition | Trạng thái hệ thống phải đúng **trước** khi use case bắt đầu |
| Postcondition | Kết quả/trạng thái mong đợi **sau** khi use case kết thúc |
| Main flow | Luồng thành công chính |
| Alternative flow | Các luồng thay thế khi điều kiện khác đi |
| Exception/Error flow | Xử lý lỗi |
| Extension point | Điểm trong use case nơi có thể mở rộng thêm hành vi tùy chọn (quan hệ `<<extend>>`) |

## 5.2 Quan hệ giữa các use case

- **include:** use case gốc luôn gọi use case được include (tái sử dụng hành vi bắt buộc).
- **extend:** use case mở rộng chỉ chạy khi thỏa điều kiện, gắn vào extension point.

## 5.3 Trừu tượng hóa (abstraction)

Trong phân tích use case, abstraction giúp **đơn giản hóa hệ thống phức tạp bằng cách tập trung vào các thao tác mức cao**, chưa sa vào chi tiết cài đặt. Nó không xóa hết độ phức tạp và không làm tăng độ phức tạp.

> **Liên hệ đề thi**
> Câu 8, 32, 38, 47. Câu 8 (cửa hàng phim) nhấn mạnh: xác định yêu cầu người dùng, vẽ use case chi tiết, kiểm thử và xác nhận hệ thống.
