import json
import pathlib
import subprocess

PRES_ID = "19lETdeIvgUEuTEA-s7WicI_TXWpZ_QbfcxFVaDhrxsE"
base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")

# Read full live presentation via slides API using gslides readonly read?
# Wait: earlier `gslides readonly read` didn't include speaker notes text directly at top-level.
# Let's check if speakerNotes text is inside `slideProperties.notesPage` in `live_slides_utf8.json`!
res = subprocess.run(["gslides", "readonly", "read", PRES_ID, "--json"], capture_output=True, text=True, encoding="utf-8")
if res.returncode != 0:
    print("READ ERROR:", res.stderr)
    raise SystemExit(1)

pres = json.loads(res.stdout)
slides = pres.get("slides", [])
print("Total slides:", len(slides))

def extract_notes(slide):
    sp = slide.get("slideProperties", {})
    np = sp.get("notesPage", {})
    notes_id = np.get("notesProperties", {}).get("speakerNotesObjectId")
    texts = []
    for el in np.get("pageElements", []):
        if notes_id and el.get("objectId") != notes_id:
            continue
        sh = el.get("shape", {})
        txt = sh.get("text", {})
        for te in txt.get("textElements", []):
            tr = te.get("textRun")
            if tr and "content" in tr:
                texts.append(tr["content"])
    return "".join(texts).strip()

expected = {x["slide"]: x["text"].strip() for x in json.loads((base / "notes_52_301_explain.json").read_text(encoding="utf-8"))}

re_ok = 0
re_bad = []
for idx in range(1, 51):
    s = slides[idx]
    t = extract_notes(s)
    if "Đáp án:" in t and "Giải thích:" in t:
        re_ok += 1
    else:
        re_bad.append((idx + 1, s.get("objectId"), t[:80]))

target_ok = 0
target_bad = []
for idx in range(51, 301):
    s = slides[idx]
    oid = s.get("objectId")
    t = extract_notes(s)
    exp = expected.get(oid, "")
    if t == exp and "Đáp án:" in t and "Giải thích:" in t:
        target_ok += 1
    else:
        target_bad.append((idx + 1, oid, t[:80], exp[:80]))

print(f"Slides 2-51 (SU26-RE untouched): {re_ok}/50 OK")
if re_bad:
    print("RE issues:", re_bad[:5])
print(f"Slides 52-301 (Target 250 slides): {target_ok}/250 exact match OK")
if target_bad:
    print("Target issues:", target_bad[:5])
