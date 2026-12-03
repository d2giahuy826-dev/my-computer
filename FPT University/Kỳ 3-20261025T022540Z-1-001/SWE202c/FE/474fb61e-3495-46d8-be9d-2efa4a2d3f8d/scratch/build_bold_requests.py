import json
import pathlib
import re

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
d = json.loads((base / "live_after_tips_utf8.json").read_text(encoding="utf-8"))
slides = d.get("slides", [])
assert len(slides) == 301

def u16_index_map(text: str):
    """Map Python str char index -> UTF-16 code unit offset."""
    offsets = [0] * (len(text) + 1)
    acc = 0
    for i, ch in enumerate(text):
        acc += len(ch.encode("utf-16-le")) // 2
        offsets[i + 1] = acc
    return offsets

def get_live_notes_id_and_text(slide):
    sp = slide.get("slideProperties", {})
    np = sp.get("notesPage", {})
    nid = np.get("notesProperties", {}).get("speakerNotesObjectId")
    texts = []
    for el in np.get("pageElements", []):
        if el.get("objectId") == nid:
            for te in el.get("shape", {}).get("text", {}).get("textElements", []):
                tr = te.get("textRun")
                if tr and "content" in tr:
                    texts.append(tr["content"])
            break
    return nid, "".join(texts)

# Core technical / Vietnamese key phrases for Giải thích (case-insensitive for English/mixed terms where safe)
KEY_PHRASES = [
    # English & hybrid SE concepts
    r"Boundary testing\s*(?:\([^)]+\))?",
    r"Requirements Worksheet",
    r"Agile Manifesto",
    r"\bAgile\b",
    r"configuration management\s*(?:\([^)]+\))?",
    r"Configuration Management",
    r"Multiplicity\s*(?:\([^)]+\))?",
    r"Class [Dd]iagram[s]?",
    r"Sequence [Dd]iagram[s]?",
    r"Activity [Dd]iagram[s]?",
    r"State [Mm]achine [Dd]iagram[s]?",
    r"Use [Cc]ase [Dd]iagram[s]?",
    r"Use [Cc]ase [Ss]cenario",
    r"Use-case model",
    r"Use [Cc]ase(?:\s+<<extend>>)?",
    r"Observer Pattern",
    r"Factory Pattern",
    r"Strategy Pattern",
    r"Bridge Pattern",
    r"Proxy Pattern",
    r"Mediator Pattern",
    r"Design [Pp]attern[s]?",
    r"\bSingleton\b",
    r"\bDecorator\b",
    r"Open-Closed|Open/Closed",
    r"Single Responsibility\s*(?:\(SRP\))?",
    r"\bSRP\b",
    r"God Class",
    r"Control class",
    r"Boundary–Control–Entity\s*(?:\(BCE\))?",
    r"Association Class",
    r"domain model|Domain model",
    r"Generalization\s*(?:\([^)]+\))?",
    r"[Aa]bstraction",
    r"Encapsulation",
    r"Decoupling",
    r"Reusable components",
    r"Modularity",
    r"Object cohesion",
    r"Functional cohesion",
    r"Communicational cohesion",
    r"Sequential cohesion",
    r"Temporal cohesion",
    r"High cohesion",
    r"Strong cohesion",
    r"Medium cohesion",
    r"\bCohesion\b",
    r"Tight common coupling",
    r"Content coupling",
    r"Common coupling",
    r"External coupling",
    r"Tight coupling",
    r"Loose message coupling",
    r"Data coupling",
    r"Message coupling",
    r"No coupling",
    r"Loose coupling",
    r"\bCoupling\b",
    r"Information Hiding",
    r"Extension point[s]?",
    r"Preconditions?|Postconditions?",
    r"Analogous estimation",
    r"Top-down approach",
    r"Incremental\s*(?:development)?",
    r"\bSashimi\b",
    r"\bWaterfall\b",
    r"V-[Mm]odel",
    r"Spiral\s*(?:Model)?",
    r"Unified Process\s*(?:\(UP\))?",
    r"\bLayered\b",
    r"Client-Server",
    r"Scrum Master",
    r"Product Owner",
    r"Development Team",
    r"Product Backlog",
    r"Sprint Backlog",
    r"Sprint Planning",
    r"Daily Scrum",
    r"Sprint Burndown Chart",
    r"Burndown\s*[Cc]hart?",
    r"\bVelocity\b",
    r"\bRetrospective\b",
    r"\bScrum\b",
    r"Planning Poker",
    r"Spike story",
    r"Whole Team",
    r"Pair [Pp]rogramming",
    r"\bKanban\b",
    r"Minimize WIP",
    r"Lean Startup",
    r"\bLean\b",
    r"\bMVP\b",
    r"Innovation accounting",
    r"Defer commitment",
    r"Establish Pull",
    r"Build\s*[–-]\s*Measure\s*[–-]\s*Learn",
    r"Build\s*->\s*Measure\s*->\s*Learn",
    r"\bWRSPM\b",
    r"Design Thinking",
    r"User [Ss]tor(?:y|ies)",
    r"Black box\s*(?:testing)?",
    r"White box\s*(?:testing)?",
    r"Unit test(?:ing)?",
    r"Regression testing",
    r"Acceptance testing",
    r"Basis [Pp]ath [Tt]esting|Basis path testing",
    r"Equivalence partitioning",
    r"[Ll]oop testing",
    r"Cyclomatic",
    r"Code [Rr]eview[s]?",
    r"Peer [Rr]eview[s]?",
    r"Code author",
    r"Peer reviewers",
    r"Defensive programming",
    r"[Rr]efactoring",
    r"Extract Method",
    r"Rename Variable",
    r"Remove Duplicated Code",
    r"Static analysis",
    r"Change [Mm]anagement",
    r"Version [Cc]ontrol",
    r"Blue-Green Deployment",
    r"Cold backup\s*(?:\([^)]+\))?",
    r"Warm standby\s*(?:\([^)]+\))?",
    r"Schedule Management Plan",
    r"Risk Assessment Workshop",
    r"Phase gates|Stage gates",
    r"Traceability(?:\s*analysis)?",
    r"\bValidation\b|\bvalidation\b",
    r"\bVerification\b|\bverification\b",
    r"Generative AI|GenAI",
    r"Amazon Q Developer",
    r"ChatGPT",
    r"Neural Network",
    r"Decision [Tt]ree",
    r"Just-In-Time\s*\(JIT\)",
    r"Customer segmentation(?:\s*analysis)?",
    r"Defect density",
    r"Code churn(?:\s*rate)?",
    r"MTTF",
    r"AES-256",
    r"Project Manager",
    r"Business Analyst",
    r"\bQA\b",
    r"Data analytics",
    r"Actionable insights",
    r"Regulatory compliance",
    r"Reliability",
    r"Scalability",
    r"Main success scenario",
    r"Initial(?:\s*(?:&|and)\s*[Ff]inal)?\s*[Ss]tates?",
    r"Transitions?",
    r"System boundaries",
    r"Stakeholders?",
    r"Continuous [Ii]ntegration|\bCI(?:/CD)?\b",
    r"NFR",
    r"10%",
    r"15 phút",
    r"2 giây",
    r"5/10 tính năng",
    r"All of the (?:answers|others)",
    r"Unused variables|Duplicated code|Memory leaks",
    r"Nodes|Edges|Leaves",
    r"Card, Conversation(?: và |, )Confirmation",
    r"Testing\s*(?:\([^)]+\))?",
    r"Debugging\s*(?:\([^)]+\))?",
    # High-signal Vietnamese core phrases
    r"phù hợp với mục đích của lớp",
    r"kiểu dữ liệu thích hợp",
    r"nhất quán với mô hình miền",
    r"rìa của các miền giá trị đầu vào",
    r"tổ chức và ghi nhận yêu cầu có hệ thống",
    r"theo dõi thay đổi yêu cầu",
    r"hỗ trợ giao tiếp trong nhóm",
    r"khả năng thích ứng với thay đổi",
    r"tính nhất quán giữa các môi trường",
    r"số lượng đối tượng tham gia một quan hệ",
    r"review thường xuyên",
    r"rõ ràng, không mơ hồ",
    r"tổ chức workshop xác thực yêu cầu",
    r"số đường đi độc lập",
    r"điều phối công việc",
    r"mở cho mở rộng, đóng với sửa đổi|mở cho mở rộng, đóng cho sửa đổi",
    r"quản lý các thay đổi của mã nguồn",
    r"phân tích phân khúc khách hàng",
    r"giao tiếp hiệu quả",
    r"đào tạo, phát triển liên tục|đào tạo nhân sự",
    r"ước lượng quy mô và thời gian|dự đoán quy mô phần mềm, công sức cần thiết và thời gian thực hiện",
    r"phát hiện lỗi",
    r"khả năng mở rộng",
    r"tăng cường sự phối hợp",
    r"điều kiện vào/thoát vòng lặp",
    r"giá trị khởi tạo biến đếm",
    r"việc khởi tạo biến điều khiển vòng lặp",
    r"đóng gói",
    r"đơn trách nhiệm",
    r"tách phần trừu tượng.*?khỏi phần cài đặt",
    r"yêu cầu phi chức năng",
    r"ôm đồm quá nhiều trách nhiệm",
    r"số lượng lớp tham gia",
    r"thiếu tính minh bạch",
    r"số liệu định lượng",
    r"nhìn lại các vòng lặp|nhìn lại vòng lặp",
    r"xác định mục tiêu chung",
    r"đặt tên biến, hàm, lớp có ý nghĩa",
    r"không thể kiểm thử được",
    r"loại bỏ các hoạt động thừa/lãng phí|loại bỏ tối đa các hoạt động không tạo giá trị",
    r"trì hoãn cam kết",
    r"xác định năng lực thực hiện của nhóm|xác định năng lực làm việc của nhóm",
    r"lượng công việc.*?hoàn thành",
    r"khối lượng công việc còn lại",
    r"thứ tự ưu tiên",
    r"giảm thiểu tác dụng phụ",
    r"làm tăng.*?nợ kỹ thuật",
    r"độ tin cậy",
    r"bảo vệ quyền riêng tư",
    r"thiên lệch trong thuật toán|thiên kiến của thuật toán",
    r"trách nhiệm giải trình",
    r"lập trình phòng thủ",
    r"trạng thái ban đầu và kết quả mong đợi",
    r"gắn kết và ăn khớp",
    r"cấu trúc tổng thể và tổ chức nền tảng",
    r"đường nét liền với đầu mũi tên rỗng",
    r"trao đổi trực tiếp với người dùng cuối|tương tác trực tiếp với người dùng cuối",
    r"rà soát yêu cầu kỹ lưỡng|rà soát kỹ",
    r"tính dễ đọc.*?và khả năng bảo trì",
    r"tính gắn kết cao",
    r"hành vi động",
    r"cấu trúc tĩnh",
    r"giảm mạnh chi phí sửa đổi",
    r"tài liệu hóa đầy đủ",
    r"phân tầng",
    r"chức năng cụ thể",
    r"khung làm việc có cấu trúc",
    r"lập lịch và phân bổ nguồn lực",
    r"các bước cài đặt dự kiến",
    r"bản đặc tả rõ ràng, chi tiết",
    r"kế hoạch quản lý tiến độ",
    r"thay đổi hành vi linh hoạt",
    r"luồng xử lý",
    r"đại diện/kiểm soát truy cập",
]

KEY_RE = re.compile("|".join(KEY_PHRASES))

def merge_intervals(spans, text=""):
    if not spans:
        return []
    cleaned = []
    for s, e in spans:
        while s < e and text and text[s].isspace():
            s += 1
        while e > s and text and text[e - 1].isspace():
            e -= 1
        if e > s:
            cleaned.append((s, e))
    if not cleaned:
        return []
    cleaned.sort()
    merged = [cleaned[0]]
    for s, e in cleaned[1:]:
        ps, pe = merged[-1]
        if s <= pe:
            merged[-1] = (ps, max(pe, e))
        else:
            merged.append((s, e))
    return merged

def find_bold_spans(full_text: str):
    """Return merged (char_start, char_end) spans to bold inside live speaker notes."""
    text = full_text.rstrip("\n")
    spans = []

    lines = text.split("\n")
    pos = 0
    for line in lines:
        line_start = pos
        line_end = pos + len(line)
        pos = line_end + 1  # +1 for '\n'

        if line.startswith("Đáp án:"):
            # Bold entire answer line
            spans.append((line_start, line_end))

        elif line.startswith("Giải thích:"):
            # Bold label "Giải thích:"
            spans.append((line_start, line_start + len("Giải thích:")))
            body_offset = line_start + len("Giải thích:")
            body = line[len("Giải thích:"):]

            # Match curated key terms/phrases
            matched_in_explain = 0
            for m in KEY_RE.finditer(body):
                spans.append((body_offset + m.start(), body_offset + m.end()))
                matched_in_explain += 1

            # Bold quoted phrases '...' inside Giải thích
            for m in re.finditer(r"'[^']{2,60}'", body):
                spans.append((body_offset + m.start(), body_offset + m.end()))
                matched_in_explain += 1

            # Fallback if very few key hits in Giải thích: bold text before first comma/period/semicolon after ':' or parentheticals
            if matched_in_explain == 0:
                m = re.search(r"[:：]\s*([^.;]{6,65})", body)
                if m:
                    spans.append((body_offset + m.start(1), body_offset + m.end(1)))
                else:
                    first_clause = re.match(r"\s*([^.;,]{6,70})", body)
                    if first_clause:
                        spans.append((body_offset + first_clause.start(1), body_offset + first_clause.end(1)))

        elif line.startswith("Mẹo:"):
            # Bold label "Mẹo:"
            spans.append((line_start, line_start + len("Mẹo:")))
            body_offset = line_start + len("Mẹo:")
            body = line[len("Mẹo:"):]

            # Bold bracket tags like [NGOẠI LỆ chọn B], [CÂU PHỦ ĐỊNH NOT], etc.
            for m in re.finditer(r"\[[^\]]+\]", body):
                spans.append((body_offset + m.start(), body_offset + m.end()))

            # Bold SWE201c warning prefix
            for m in re.finditer(r"SWE201c\s*\([^)]+\)", body):
                spans.append((body_offset + m.start(), body_offset + m.end()))

            # Bold quoted trigger phrases '...'
            for m in re.finditer(r"'[^']{2,70}'", body):
                spans.append((body_offset + m.start(), body_offset + m.end()))

            # Bold decisive target after -> or = (up to ; or . or end, excluding '; loại...' tail)
            for m in re.finditer(r"(?:->|=)\s*([^;.\n]+)", body):
                seg = m.group(1).strip()
                # trim trailing explanations if separated by '; ' already handled, or ':' if prefix
                if seg:
                    s_idx = body_offset + m.start(1)
                    e_idx = s_idx + len(seg)
                    spans.append((s_idx, e_idx))

            # Also bold explicit standalone answer cues like "chọn A", "chọn B", "chọn C", "chọn D", "chọn E" or "(A, B, C)"
            for m in re.finditer(r"\bchọn\s+(?:ngay\s+|đủ\s+|cả\s+\d+(?:\s*ý)?\s*:?\s*)?[A-E](?:\s*,\s*[A-E])*", body):
                spans.append((body_offset + m.start(), body_offset + m.end()))

    return merge_intervals(spans, text)

requests = []
stats = []

for idx in range(1, 301):
    s = slides[idx]
    nid, live_text = get_live_notes_id_and_text(s)
    assert nid and "Đáp án:" in live_text and "Giải thích:" in live_text and "Mẹo:" in live_text, f"Slide {idx+1} missing sections!"

    u16 = u16_index_map(live_text)
    spans = find_bold_spans(live_text)
    bold_chars = sum(e - st for st, e in spans)
    total_chars = len(live_text.rstrip("\n"))
    ratio = bold_chars / max(1, total_chars)
    stats.append((idx + 1, len(spans), ratio, live_text, spans))

    # First reset bold=false on ALL so state is deterministic
    requests.append({
        "updateTextStyle": {
            "objectId": nid,
            "textRange": {"type": "ALL"},
            "style": {"bold": False},
            "fields": "bold"
        }
    })
    for st, e in spans:
        requests.append({
            "updateTextStyle": {
                "objectId": nid,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": u16[st],
                    "endIndex": u16[e]
                },
                "style": {"bold": True},
                "fields": "bold"
            }
        })

print(f"Total slides processed: {len(stats)}")
print(f"Total raw API requests: {len(requests)}")
print(f"Min/Avg/Max bold spans per slide: {min(x[1] for x in stats)} / {sum(x[1] for x in stats)/len(stats):.1f} / {max(x[1] for x in stats)}")
print(f"Min/Avg/Max bold char ratio: {min(x[2] for x in stats):.2%} / {sum(x[2] for x in stats)/len(stats):.2%} / {max(x[2] for x in stats):.2%}")

# Show 6 sample previews (one from each set)
for sample_slide in [2, 52, 102, 152, 202, 252]:
    row = stats[sample_slide - 2]
    txt = row[3].rstrip("\n")
    preview = []
    last = 0
    for st, e in row[4]:
        preview.append(txt[last:st])
        preview.append("**" + txt[st:e] + "**")
        last = e
    preview.append(txt[last:])
    print(f"\n--- Preview Slide {sample_slide} (ratio {row[2]:.1%}) ---")
    print("".join(preview))

# Split requests safely by slide groups (30 slides per batch = ~240-300 requests per batch)
# Actually group `requests` strictly at slide boundaries!
slide_req_groups = []
cur_group = []
cur_slides = 0
for req in requests:
    if req["updateTextStyle"]["textRange"].get("type") == "ALL":
        if cur_slides >= 30:
            slide_req_groups.append(cur_group)
            cur_group = []
            cur_slides = 0
        cur_slides += 1
    cur_group.append(req)
if cur_group:
    slide_req_groups.append(cur_group)

for gi, grp in enumerate(slide_req_groups, 1):
    p = base / f"bold_batch_{gi:02d}.json"
    p.write_text(json.dumps({"requests": grp}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {p.name}: {len(grp)} requests")
