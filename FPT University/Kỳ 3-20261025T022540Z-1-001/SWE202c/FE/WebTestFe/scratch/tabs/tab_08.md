# 8. Kiểm thử phần mềm

## 8.1 Mục đích và phân biệt khái niệm

- **Testing** phát hiện lỗi; **debugging** tìm nguyên nhân và sửa lỗi. Testing diễn ra trước debugging.
- Mục đích chính của kiểm thử là phát hiện lỗi để sửa, không phải tăng ngân sách hay kéo dài tiến độ.
- **Verification:** "Ta có xây sản phẩm đúng cách không?" (so với đặc tả). **Validation:** "Ta có xây đúng sản phẩm không?" (so với nhu cầu người dùng).

## 8.2 Các mức kiểm thử

- **Unit:** từng hàm/lớp.
- **Integration:** sự phối hợp giữa các module.
- **System:** toàn hệ thống.
- **Acceptance:** nguyên tắc quan trọng nhất là **phù hợp với kỳ vọng người dùng**, chứ không phải độ phủ mã hay tốc độ chạy test.

## 8.3 Kỹ thuật thiết kế test case

| Kỹ thuật | Loại | Ý chính |
| :--- | :--- | :--- |
| **Equivalence partitioning** | Black-box | Chia đầu vào thành các phân vùng hợp lệ và không hợp lệ; mỗi phân vùng chọn đại diện; giảm số test case mà vẫn giữ độ phủ |
| **Boundary testing** | Black-box | Kiểm thử ở **rìa miền giá trị** (nhỏ nhất, lớn nhất, ngay trong và ngay ngoài biên) vì lỗi hay xuất hiện ở đó |
| **Basis path testing (flow graph)** | White-box | Yếu tố then chốt là **số đường đi độc lập** = độ phức tạp cyclomatic V(G) = E − N + 2 (E: số cạnh, N: số nút) |

**Ví dụ boundary:** trường tuổi hợp lệ từ 18 đến 60. Phân vùng: dưới 18 (không hợp lệ), 18 đến 60 (hợp lệ), trên 60 (không hợp lệ). Giá trị biên nên thử: 17, 18, 19, 59, 60, 61.

Kiểm thử tải và thiết kế giao diện không thuộc kỹ thuật equivalence partitioning. Giao diện, màu sắc, cấu hình mạng không liên quan tới việc chọn test case từ flow graph.

> **Liên hệ đề thi**
> Câu 2, 9, 20, 30, 34, 36, 44.
