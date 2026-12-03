import concurrent.futures
import json
import pathlib
import subprocess
import urllib.request

PRES_ID = "19lETdeIvgUEuTEA-s7WicI_TXWpZ_QbfcxFVaDhrxsE"
base = pathlib.Path(r"C:\Users\d2gia\.gemini\antigravity\brain\474fb61e-3495-46d8-be9d-2efa4a2d3f8d\scratch")
img_dir = base / "all_300_imgs"
img_dir.mkdir(exist_ok=True)

res = subprocess.run(["gslides", "readonly", "read", PRES_ID, "--json"], capture_output=True, text=True, encoding="utf-8")
if res.returncode != 0:
    raise RuntimeError(res.stderr)
pres = json.loads(res.stdout)
(base / "live_fresh_301.json").write_text(json.dumps(pres, ensure_ascii=False), encoding="utf-8")

slides = pres["slides"]
assert len(slides) == 301

tasks = []
for idx in range(1, 301):
    s = slides[idx]
    img_url = None
    for el in s.get("pageElements", []):
        im = el.get("image", {})
        if im.get("contentUrl"):
            img_url = im["contentUrl"]
            break
    assert img_url, f"Missing image on slide {idx+1}"
    tasks.append((idx + 1, img_url))

def download_one(item):
    slide_num, url = item
    out = img_dir / f"slide_{slide_num:03d}.png"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        out.write_bytes(r.read())
    return slide_num

with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    done = list(ex.map(download_one, tasks))

print(f"Downloaded {len(done)}/300 slide images to {img_dir}")
