# 6. Mẹo nhận biết đáp án nhanh (Đặc thù SWE201c)

*Trong 100 câu SWE201c, chữ cái đáp án **rải đều cả A, B, C, D, E** (trong đó **B** và **C** xuất hiện nhiều hơn hẳn A ở đề RE). Tuyệt đối không dùng mẹo "chọn A" của SWE202c!*

## 6.1 Nhận diện nhanh theo cụm từ khóa chuyên ngành

| Chủ đề | Thấy từ khóa này trong câu hỏi / đáp án | Chọn ngay |
| :--- | :--- | :--- |
| **Cohesion** | *Strong* (2 types) | **Object, functional** (**C**) |
| **Cohesion** | *Medium* (2 types) | **Communicational, sequential** (**C**) |
| **Cohesion** | *Activated at the same time* / *LEAST desirable* | **Temporal** (**D** / **C**) |
| **Coupling** | *Tight* (3 types) \| *Global data/variable* | **Content, Common, External** (**B**) \| **Tight common** (**A**) |
| **Coupling** | *Loose* (3 types) \| *Parameters/message passing* | **Data, Message, None** (**C**) \| **Loose message** (**C**) |
| **Cutover** | *Ready for a full setup and install* | **Cold backup** (**C**) |
| **Cutover** | *Running and ready for installation* | **Warm standby** (**B**) |
| **Deployment** | *Switching between two environments* | **Blue-Green Deployment** (**A**) |
| **Mô hình** | *Overlap design & coding (short on time)* | **Sashimi** (**A**) |
| **Mô hình** | *Parallel development and testing* | **V-Model** (**B**) |
| **Mô hình** | *Right side of V-model* | **Project test & validation** (**D**) |
| **Mô hình** | *First step of Spiral Model* | **Determine objectives** (**C**) |
| **Mô hình** | *Elaboration phase (UP)* | **Requirements Gathering** (**B**) |
| **Agile/Scrum** | *Prioritizes work* | **Product Owner** (**D**) |
| **Agile/Scrum** | *15-min sync* | **Daily Scrum** (**C**) |
| **Agile/Scrum** | *Burndown chart* | **Remaining work vs time** |
| **Agile/Scrum** | *Velocity* | **Work completed in a sprint** (**D**) |
| **XP** | *Cannot estimate a story* \| *2 programmers 1 machine* | **Spike story** (**D**) \| **Pair Programming** (**A**) |
| **Lean** | *Increase productivity* \| *Defer commitment* \| *Establish Pull* | **Reduce useless activity** (**C**) \| **Enough info** (**C**) \| **Actual customer demand** (**A**) |
| **Lean Startup** | *Step 1* \| *Test assumptions* \| *Measure progress* | **Build** (**B**) \| **Learn** (**C**) \| **Innovation accounting** (**B**) |
| **User Story & WRSPM** | *"Easy to use"* \| *NOT component* \| *WRSPM* | **Not testable** (**B**) \| **Template** (**B**) \| **World, Req, Spec, Prog, Machine** (**B**) |
| **Static analysis** | *3 errors detected* \| *Unused ___* | **Unused variables, Duplicated code, Memory leaks** (**A,C,D**) \| **component** (**A**) |

## 6.2 Cảnh giác nhóm câu hỏi PHỦ ĐỊNH / NGOẠI LỆ trong SWE201c

Đề SWE201c rất thích hỏi phủ định (`NOT`, `FALSE`, `LEAST`) — chỉ cần đọc lướt thiếu chữ **NOT** là chọn ngược ngay:

- **NOT** benefits of Unified Process (RE Q6) → **C** (*Easy to understand and implement*)
- **NOT** use Unified Process (RE Q39) → **B** (*Very small, simple project...*)
- **NOT** a core property of Kanban (RE Q33) → **A** (*Daily stand-up*)
- **NOT** a limitation of Waterfall model (FE Q30) → **D** (*It is not suitable for big projects*)
- **NOT** true for Waterfall, V-model and Sashimi (FE Q42) → **C** (*Good for a startup implementing a new idea...*)
- **NOT** key components of user stories (RE Q17) → **B** (*Template*)
- **LEAST** desirable cohesion (FE Q37) → **C** (*Functionality which occurs around the same time*)
- **FALSE** statement about Observer Pattern (FE Q39) → **A** (*Subject cannot pass an instance of itself...*)
- **FALSE** statement about CI/CD & Testing (RE Q21) → **B**
- **"All of the answers / All of the others":** trong SWE201c, các câu có *"All of the answers/others"* (RE Q34 **E**, RE Q35 **C**, FE Q27 **D**) đều là đáp án đúng!
