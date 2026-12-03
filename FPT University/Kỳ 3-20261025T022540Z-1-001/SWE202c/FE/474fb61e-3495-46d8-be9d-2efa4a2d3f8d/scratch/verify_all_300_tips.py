import json
import pathlib
import subprocess

PRES_ID = "19lETdeIvgUEuTEA-s7WicI_TXWpZ_QbfcxFVaDhrxsE"
base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")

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

expected = {x["slide"]: x["text"].strip() for x in json.loads((base / "notes_2_301_tips.json").read_text(encoding="utf-8"))}

ok = 0
bad = []
for idx in range(1, 301):
    s = slides[idx]
    oid = s.get("objectId")
    t = extract_notes(s)
    exp = expected.get(oid, "")
    if t == exp and "Đáp án:" in t and "Giải thích:" in t and "Mẹo:" in t:
        ok += 1
    else:
        bad.append((idx + 1, oid, t[:80], exp[:80]))

print(f"Slides 2-301 (all 300 question slides): {ok}/300 exact match OK")
if bad:
    print("Issues:", bad[:5])
