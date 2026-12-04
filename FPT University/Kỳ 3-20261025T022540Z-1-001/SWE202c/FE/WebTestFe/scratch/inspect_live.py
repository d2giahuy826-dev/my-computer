import json, pathlib

base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
raw = (base / "live_slides.json").read_bytes()
text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8")
d = json.loads(text)
(base / "live_slides_utf8.json").write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")

slides = d.get("slides", [])
print("Total slides:", len(slides))
for idx in [0, 1, 2, 50, 51, 100, 101, 150, 151, 200, 201, 250, 251, 300]:
    s = slides[idx]
    oid = s.get("objectId")
    notes = s.get("notes", "")
    print(f"Slide {idx+1} (idx {idx}): id={oid} | notes={notes[:120]!r}")

# Check uploaded PDFs
up = base.parent / ".user_uploaded"
for f in sorted(up.iterdir()):
    print("Uploaded:", f.name, f.stat().st_size)

# Save clean slides_52_301.json
out = []
for i in range(51, 301):
    s = slides[i]
    out.append({
        "slide_num": i + 1,
        "index": i,
        "objectId": s.get("objectId"),
        "notes": s.get("notes", ""),
    })
(base / "slides_52_301.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("Saved slides_52_301.json:", len(out))
