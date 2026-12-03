# 3. Yêu cầu phần mềm, WRSPM, User Story (3C) & Design Thinking

## 3.1 User Requirement vs System Specification & Tỷ lệ thời gian

- **Khác biệt giữa User Requirement và System Specification** (RE Q44 — **C**):
  - *User requirements* tập trung vào **hệ thống cần làm gì** (*what the system should do*).
  - *System specifications* **ràng buộc cách hệ thống đáp ứng nhu cầu đó** (*constrain how the system will meet those needs*).
- **Tỷ lệ thời gian khuyến nghị cho giai đoạn Requirements** (RE Q29 — **C**): **10%**.

## 3.2 Functional vs Non-functional Requirement (NFR)

- **Ví dụ Functional Requirement** (FE Q44 — **A**): *"Users must be able to log in with a username and password"*.
- **Ví dụ Non-functional Requirement (Hiệu năng)** (FE Q18 — **B**): *"The system should respond within 2 seconds"*.
- **Ví dụ Non-functional Requirement (Bảo mật)** (RE Q7 — **B**): *"Encrypt sensitive data with AES-256"* *(các phương án như allow password reset, allow adding users, generate monthly reports đều là functional)*.

## 3.3 Mô hình WRSPM

- **WRSPM là viết tắt của** (FE Q28 — **B**): **World, Requirement, Specification, Program and Machine**.
- **Mục đích của mô hình WRSPM** (RE Q22, FE Q22 — **A**): đảm bảo **đặc tả đáp ứng đúng yêu cầu** (*specifications meet the requirements*).

## 3.4 User Story (3 C's) & Design Thinking

- **3 thành phần cốt lõi của User Story (3 C's):** **Card, Conversation, Confirmation** → **Template** KHÔNG phải thành phần cốt lõi (RE Q17 — **B**).
- **Lỗi của User Story *"I want the software to be easy to use"*:** **It is not testable** (không kiểm thử được — RE Q9, Q47 — **B**).
- **Design Thinking – giai đoạn 'Define'** (FE Q29 — **A**): diễn đạt rõ bài toán bạn hướng tới giải quyết (*Articulating the problem you aim to solve*).

> **Mẹo nhớ nhanh:**
> - Thấy *"easy to use"* → **B (*not testable*)**.
> - Thấy *NOT component of user stories* → **B (*Template*)**.
> - Thấy *WRSPM stands for* → **B** (*World, Requirement, Specification, Program, Machine*); *Purpose of WRSPM* → **A**.
