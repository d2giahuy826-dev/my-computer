import json
import pathlib
import re

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
raw = json.loads((base / "ocr_300_bbox.json").read_text(encoding="utf-8-sig"))
notes = json.loads((base / "notes_2_301_tips.json").read_text(encoding="utf-8"))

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

def clean_text(t: str) -> str:
    t = t.strip()
    # Strip trailing OCR artifacts from radio/checkbox icons like " _" or " O"
    t = re.sub(r"\s+[_|]+$", "", t)
    # Strip leading A. / B. / C. / D. / E. / F. if present
    t = re.sub(r"^[A-F][.)]\s+", "", t)
    # Common tiny OCR typos in this dataset
    fixes = {
        "neuork": "network",
        "GOI ": "GUI ",
        "softy.'are": "software",
        "softyare": "software",
        "beueen": "between",
        "Identify'": "Identify",
        "simplify'": "simplify",
        "softy'are": "software",
        "sofuvare": "software",
        "softvare": "software",
        "netvvork": "network",
        "vvork": "work",
        "betvveen": "between",
        "vvhich": "which",
        "vvith": "with",
        "Observ'er": "Observer",
        "req uirements": "requirements",
    }
    for k, v in fixes.items():
        t = t.replace(k, v)
    return re.sub(r"\s+", " ", t).strip()

parsed = []
warnings = []

for i, (item, note) in enumerate(zip(raw, notes)):
    slide_num = i + 2
    set_name, q_num, subj = get_set_info(i)
    w = item["width"]
    h = item["height"]

    # Sort top-to-bottom
    lines = sorted(item["lines"], key=lambda l: (l["y"], l["x"]))

    # Filter header/footer noise
    body = []
    for l in lines:
        tx = l["text"].strip()
        if not tx:
            continue
        if l["y"] < h * 0.25 and re.fullmatch(r"MULTIPLE\s*CHOICE", tx, re.I):
            continue
        if l["x"] > w * 0.55 and (re.match(r"^(?:FE|RE)\s*Q\d+", tx, re.I) or re.fullmatch(r"\d{3}\.png", tx, re.I)):
            continue
        if l["y"] > h * 0.82 and re.fullmatch(r"\d{1,3}", tx):
            continue
        if re.fullmatch(r"[oO0□■•·]+", tx):
            continue
        body.append(l)

    if not body:
        warnings.append({"slide": slide_num, "reason": "empty_body"})
        continue

    # Detect indentation jump between question lines and option lines
    # Note: handle fill-in-the-blank questions like Slide 275 where line 0 starts after ____
    q_x = min(l["x"] for l in body[:2]) if len(body) >= 2 and body[0]["text"].strip().startswith(("in ", "is ", "are ")) else body[0]["x"]
    # Estimate normal line height
    med_h = sorted(l["h"] for l in body)[len(body) // 2]

    # Look for first line where x jumps noticeably right (> q_x + 12) OR after question-ending punctuation (?, :, Select ...)
    q_lines = []
    opt_raw_lines = []
    in_opts = False

    for idx_l, l in enumerate(body):
        tx = l["text"].strip()
        if not in_opts:
            # Check if this line is indented relative to q_x (meaning options started!)
            # Make sure we already have at least 1 question line!
            if idx_l >= 1 and l["x"] > q_x + max(12.0, med_h * 0.6):
                in_opts = True
            # Or explicit A. / A) prefix
            elif idx_l >= 1 and re.match(r"^A[.)]\s+", tx):
                in_opts = True
            # Or previous question line ended with ? or : or (Select...) and vertical gap is big or next line looks like option
            elif idx_l >= 1:
                prev_tx = body[idx_l - 1]["text"].strip()
                dy = l["y"] - body[idx_l - 1]["y"]
                prev_ends_q = prev_tx.endswith("?") or prev_tx.endswith(":") or "Select" in prev_tx or "select" in prev_tx
                if prev_ends_q and (dy > med_h * 1.45 or not re.match(r"^[a-z]", tx)):
                    # special check for "Select THREE..." line itself
                    if not re.match(r"^(?:Select|Choose)\b", tx, re.I):
                        in_opts = True

        if in_opts:
            opt_raw_lines.append(l)
        else:
            q_lines.append(l)

    # Group opt_raw_lines into distinct options A, B, C, ...
    # If an option wraps across 2 lines: either dy is small (< med_h * 1.45) and no explicit letter prefix,
    # Wait: let's inspect typical dy between options vs wrapped lines!
    options_grouped = []
    if opt_raw_lines:
        opt_x = min(l["x"] for l in opt_raw_lines)
        for l in opt_raw_lines:
            tx = l["text"].strip()
            has_letter = bool(re.match(r"^[A-F][.)]\s+", tx))
            if not options_grouped:
                options_grouped.append([l])
            else:
                prev_l = options_grouped[-1][-1]
                dy = l["y"] - prev_l["y"]
                # Line wrap heuristic: small vertical gap AND starts close in y (same paragraph)
                if has_letter:
                    options_grouped.append([l])
                elif dy < med_h * 1.55 and (l["text"].strip()[0:1].islower() or not prev_l["text"].strip().endswith((".", "?", "!"))):
                    # Could still be a separate short option if ALL options are tightly spaced!
                    # Let's check median dy across opt_raw_lines!
                    options_grouped[-1].append(l)
                else:
                    options_grouped.append([l])

    # Wait: if tightly spaced options got merged, check! Usually options in Coursera have dy ~ 1.8*h to 2.5*h, while wrapped lines have dy ~ 1.15*h to 1.35*h.
    # Let's compute gap distribution if len(options_grouped) < 3 and len(opt_raw_lines) >= 3:
    if len(options_grouped) < 3 and len(opt_raw_lines) >= 3:
        # Fallback: split every line that starts at ~opt_x unless wrapped
        dys = [opt_raw_lines[k]["y"] - opt_raw_lines[k - 1]["y"] for k in range(1, len(opt_raw_lines))]
        if dys:
            max_dy = max(dys)
            min_dy = min(dys)
            thresh = (max_dy + min_dy) / 2.0 if max_dy > min_dy * 1.3 else min_dy * 0.8
            options_grouped = [[opt_raw_lines[0]]]
            for k in range(1, len(opt_raw_lines)):
                if opt_raw_lines[k]["y"] - opt_raw_lines[k - 1]["y"] >= thresh:
                    options_grouped.append([opt_raw_lines[k]])
                else:
                    options_grouped[-1].append(opt_raw_lines[k])

    options = []
    for oi, grp in enumerate(options_grouped):
        if oi >= 6:
            break
        key = chr(ord("A") + oi)
        txt = clean_text(" ".join(x["text"].strip() for x in grp))
        if oi >= 3 and re.fullmatch(r"[Ff]\.?", txt):
            continue
        options.append({"key": key, "text": txt})

    q_text = clean_text(" ".join(x["text"].strip() for x in q_lines))

    # Manual exact overrides for the 2 OCR blank/short-% slides (verified from images)
    if slide_num == 230:
        options = [
            {"key": "A", "text": "0%"},
            {"key": "B", "text": "3-5%"},
            {"key": "C", "text": "10%"},
            {"key": "D", "text": "20%"},
        ]
    elif slide_num == 275:
        q_text = "____ in Lean Startup is a framework that helps startups measure their progress and make informed decisions based on validated learning rather than traditional accounting metrics."

    nt_lines = note["text"].strip().split("\n")
    ans_str = nt_lines[0].replace("Đáp án:", "").strip()
    ans_keys = [a.strip() for a in ans_str.split(",") if a.strip()]
    explain_str = nt_lines[1].replace("Giải thích:", "").strip() if len(nt_lines) > 1 else ""
    tip_str = nt_lines[2].replace("Mẹo:", "").strip() if len(nt_lines) > 2 else ""

    opt_keys = {o["key"] for o in options}
    missing_ans = [k for k in ans_keys if k not in opt_keys]

    if len(options) < 3 or len(options) > 6 or missing_ans or not q_text:
        warnings.append({
            "slide": slide_num,
            "set": set_name,
            "q": q_num,
            "q_text": q_text,
            "opts": options,
            "ans": ans_keys,
            "missing_ans": missing_ans,
            "med_h": med_h,
            "q_x": q_x,
            "raw_lines": [(l["x"], l["y"], l["h"], l["text"]) for l in body],
        })

    parsed.append({
        "id": i + 1,
        "slide": slide_num,
        "subject": subj,
        "set": set_name,
        "qNum": q_num,
        "question": q_text,
        "options": options,
        "answer": ans_keys,
        "multi": len(ans_keys) > 1,
        "explanation": explain_str,
        "tip": tip_str,
    })

(base / "quiz_300_parsed.json").write_text(json.dumps(parsed, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "quiz_300_warnings.json").write_text(json.dumps(warnings, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"Total parsed: {len(parsed)} | Warnings: {len(warnings)}")
for w in warnings[:10]:
    print(f"  WARN Slide {w['slide']} ({w['set']} Q{w['q']}): opts={len(w['opts'])}, ans={w['ans']}, missing={w['missing_ans']} | q={w['q_text'][:60]}")
