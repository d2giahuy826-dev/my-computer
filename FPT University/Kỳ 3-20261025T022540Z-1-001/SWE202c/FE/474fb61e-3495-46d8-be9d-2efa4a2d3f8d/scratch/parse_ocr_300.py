import json
import pathlib
import re

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
raw_ocr = json.loads((base / "ocr_300.json").read_text(encoding="utf-8-sig"))
notes = json.loads((base / "notes_2_301_tips.json").read_text(encoding="utf-8"))

assert len(raw_ocr) == 300
assert len(notes) == 300

SETS = [
    ("SWE202c - SU26 - RE", 0, 50, "SWE202c"),
    ("SWE202c - SU26 - FE", 50, 100, "SWE202c"),
    ("SWE202c - SP26 - RE", 100, 150, "SWE202c"),
    ("SWE202c - SP26 - FE", 150, 200, "SWE202c"),
    ("SWE201c - SU26 - RE", 200, 250, "SWE201c"),
    ("SWE201c - SU26 - FE", 250, 300, "SWE201c"),
]

def get_set_info(idx):
    for name, s, e, subj in SETS:
        if s <= idx < e:
            return name, idx - s + 1, subj
    raise ValueError(idx)

# Strip slide headers/footers like "MULTIPLE CHOICE", "101", "FE Q1 (Slide 51)", "000.png", etc.
NOISE_RE = re.compile(r"^(?:MULTIPLE\s*CHOICE|SINGLE\s*CHOICE|SELECT\s*\d+|FE\s*Q\d+.*|RE\s*Q\d+.*|\d{1,3})$", re.I)
OPT_RE = re.compile(r"^([A-F])[.)\]:]\s*(.*)$")
OPT_BARE_RE = re.compile(r"^([A-F])\s+([A-Z\"'].*)$")

parsed = []
warnings = []

for i, (item, note) in enumerate(zip(raw_ocr, notes)):
    slide_num = i + 2
    set_name, q_num, subj = get_set_info(i)
    lines = [l.strip() for l in item["lines"] if l.strip()]

    # Remove trailing page number if it's purely digits at the end
    while lines and re.fullmatch(r"\d{1,3}", lines[-1]):
        lines.pop()

    # Remove top "MULTIPLE CHOICE" or slide markers like "FE Q1 (Slide 51)" or "000.png"
    cleaned = []
    for li, l in enumerate(lines):
        if li < 3 and (re.fullmatch(r"MULTIPLE\s*CHOICE", l, re.I) or re.match(r"^(?:FE|RE)\s*Q\d+", l, re.I) or re.fullmatch(r"\d{3}\.png", l, re.I)):
            continue
        cleaned.append(l)

    q_lines = []
    options = []
    cur_opt = None

    for l in cleaned:
        m = OPT_RE.match(l)
        if not m and options:
            # Handle rare OCR missing dot on option e.g. "B Layered" or "D All of the others"
            mb = OPT_BARE_RE.match(l)
            if mb:
                m = mb
        # Special guard: make sure next letter makes sense sequentially (A, B, C, D, E, F)
        if m:
            letter = m.group(1)
            expected_next = chr(ord("A") + len(options))
            if letter == expected_next or (not options and letter == "A"):
                if cur_opt:
                    options.append(cur_opt)
                cur_opt = {"key": letter, "text": m.group(2).strip()}
                continue
        if cur_opt:
            cur_opt["text"] = (cur_opt["text"] + " " + l).strip()
        else:
            q_lines.append(l)

    if cur_opt:
        options.append(cur_opt)

    question_text = " ".join(q_lines).strip()
    # Fix common OCR artifacts in question_text
    question_text = re.sub(r"\s+", " ", question_text)

    # Parse note fields
    nt_lines = note["text"].strip().split("\n")
    ans_str = nt_lines[0].replace("Đáp án:", "").strip()
    ans_keys = [a.strip() for a in ans_str.split(",") if a.strip()]
    explain_str = nt_lines[1].replace("Giải thích:", "").strip() if len(nt_lines) > 1 else ""
    tip_str = nt_lines[2].replace("Mẹo:", "").strip() if len(nt_lines) > 2 else ""

    opt_keys = {o["key"] for o in options}
    missing_ans = [k for k in ans_keys if k not in opt_keys]
    empty_opts = [o["key"] for o in options if not o["text"]]

    if not question_text or len(options) < 3 or missing_ans or empty_opts:
        warnings.append({
            "slide": slide_num,
            "set": set_name,
            "q": q_num,
            "q_text": question_text[:80],
            "opts": [(o["key"], o["text"][:40]) for o in options],
            "ans": ans_keys,
            "missing_ans": missing_ans,
            "empty_opts": empty_opts,
            "raw": lines,
        })

    parsed.append({
        "id": i + 1,
        "slide": slide_num,
        "subject": subj,
        "set": set_name,
        "qNum": q_num,
        "question": question_text,
        "options": options,
        "answer": ans_keys,
        "multi": len(ans_keys) > 1,
        "explanation": explain_str,
        "tip": tip_str,
    })

(base / "quiz_300_parsed.json").write_text(json.dumps(parsed, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "quiz_300_warnings.json").write_text(json.dumps(warnings, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"Parsed: {len(parsed)} questions")
print(f"Warnings: {len(warnings)}")
for w in warnings[:15]:
    print(f"  Slide {w['slide']} ({w['set']} Q{w['q']}): opts={len(w['opts'])}, missing_ans={w['missing_ans']}, empty={w['empty_opts']} | raw={w['raw']}")
