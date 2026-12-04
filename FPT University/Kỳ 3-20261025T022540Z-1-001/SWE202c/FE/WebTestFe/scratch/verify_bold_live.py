import json
import pathlib
import subprocess

PRES_ID = "19lETdeIvgUEuTEA-s7WicI_TXWpZ_QbfcxFVaDhrxsE"
res = subprocess.run(["gslides", "readonly", "read", PRES_ID, "--json"], capture_output=True, text=True, encoding="utf-8")
if res.returncode != 0:
    print("READ ERROR:", res.stderr)
    raise SystemExit(1)

pres = json.loads(res.stdout)
slides = pres.get("slides", [])
print("Total slides:", len(slides))

bolded_slides = 0
missing_bold = []
samples = {}

for idx in range(1, 301):
    s = slides[idx]
    np = s.get("slideProperties", {}).get("notesPage", {})
    nid = np.get("notesProperties", {}).get("speakerNotesObjectId")
    el = [e for e in np.get("pageElements", []) if e.get("objectId") == nid][0]
    runs = [te["textRun"] for te in el.get("shape", {}).get("text", {}).get("textElements", []) if "textRun" in te]
    bold_runs = [r for r in runs if r.get("style", {}).get("bold") is True]
    nonbold_runs = [r for r in runs if not r.get("style", {}).get("bold")]
    if bold_runs and nonbold_runs:
        bolded_slides += 1
    else:
        missing_bold.append((idx + 1, len(bold_runs), len(nonbold_runs)))
    if (idx + 1) in (2, 52, 102, 152, 202, 252, 301):
        rendered = []
        for r in runs:
            c = r.get("content", "")
            if r.get("style", {}).get("bold"):
                rendered.append(f"[{c}]")
            else:
                rendered.append(c)
        samples[idx + 1] = "".join(rendered).strip()

print(f"Slides 2-301 with mixed bold/regular contrast: {bolded_slides}/300 OK")
if missing_bold:
    print("Issues:", missing_bold[:10])
for k, v in samples.items():
    print(f"\n=== Live Slide {k} ===")
    print(v)
