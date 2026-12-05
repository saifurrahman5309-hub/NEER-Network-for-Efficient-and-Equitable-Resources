# HANDOFF 2 — Pick and cut the best parts of my real-world clips

**Paste this whole file into a fresh Claude chat.** Your job: look at contact-sheet images I upload, decide which segments to keep, and give me a cut list that a script runs. You do **not** need the video files, only small images.

---

## 1. Project in one paragraph
**NEER (নীর)** is a Bangladesh fisheries-supply-chain app. I am making a 3-minute pitch video (Aethermind 2026 hackathon, team HIGH_LATENCY). The video is dark infographic slides with **dimmed real footage behind them**. Another chat builds the page; **your job is only the footage**: choose clean, usable segments and tell me exactly how to cut them.

## 2. My clips (12 files; names only, you have not seen them yet). I already rejected `01_arot_ice_transport` and `04_qr_logistics` because they had weird writing on them.
| File | Size |
|---|---|
| 00_cinematic_sunrise_boats.mp4 | 5.9M |
| 01_river_boat.mp4 | 20M |
| 02_bd_boats_aerial.mp4 | 12M |
| 02_hilsa_catch.mp4 | 2.1M |
| 02_hilsa_icing.mp4 | 7.2M |
| 03_ctg_fishery_ghat.mp4 | 73M |
| 03_fish_ghat.mp4 | 33M |
| 03_ice_box_loading.mp4 | 3.6M |
| 04_bd_fish_auction.mp4 | 14M |
| 04_bd_fish_truck.mp4 | 33M |
| 05_bd_live_fish_transport.mp4 | 11M |
| 05_cold_truck.mp4 | 702k |

Folder on my PC: `/mnt/SamsungSSD/NEER-Network-for-Efficient-and-Equitable-Resources/documentations/video_script/Videos/neer_clips`

## 3. Known problems
- **Most clips come from Bangladeshi news channels and show a channel logo (usually a corner).** Fix by cropping or zooming; if the logo is in the centre, or text overlays the whole frame, drop that segment.
- Two clips with weird on-screen writing and third-party YouTube QR codes were already removed; if any remaining clip has similar writing, drop that segment (we draw our own QR card).
- News-style lower-third text bars and tickers: crop out or avoid those seconds.
- I accept that news footage is used as a **dimmed, blurred backdrop**, not as the hero visual. Prefer clean seconds anyway.
- No people's faces in close-up if avoidable; no graphic or distressing content.

## 4. What I need from you
Pick segments for these **scene slots**. Segments are **5-12 seconds**, a bit longer than needed so the editor can trim; the final video uses each as a looping, dimmed backdrop.

| Slot (output name) | Where it is used | Wanted content |
|---|---|---|
| `scene_hook_1`, `scene_hook_2`, `scene_hook_3` | 0:00-0:32 opening | Dawn boats, busy ghat, hands weighing or passing fish; atmospheric |
| `scene_record_1` | Step 1 Record | Fish being caught or landed, river boat |
| `scene_match_1`, `scene_match_2` | Step 4 Match (weights / handover) | Fish auction, weighing, crates changing hands, ice-box loading, fish being moved or transported |
| `scene_rescue_1`, `scene_rescue_2` | Step 5 Rescue | Icing fish, ice-box loading, refrigerated or ordinary truck |
| `scene_sdg_1` | SDG scene | Wide aerial boats / river, calm and clean |
| `scene_future_1`, `scene_future_2` | Pilot scene | Ghat wide shot, fish transport |

Scenes 4 (Consent), 5 (QR receipt) and 8 (Audit) use no footage.
If a slot has no good footage, say so; do not force a bad clip.

## 5. Workflow (do exactly this, step by step)
**Step A: I make contact sheets** with the script in section 6 and upload the images to you in batches (keep each batch to about 6-8 sheet images so I do not hit limits; start with the clips most likely to be useful: 00, 02_hilsa_*, 03_*, 04_bd_*, 05_*). Each frame shows its timestamp (every 2 seconds) and the filename.

**Step B: For each sheet, you tell me per segment:**
- keep / crop / drop, with start and end seconds,
- where any logo, watermark or text sits, and the **crop fractions** to remove it (section 7),
- which scene slot it fits.
Be honest when a frame is too small to judge; ask me for a closer frame at a specific time instead of guessing.

**Step C: After all batches, you give me ONE final `cuts.csv`** (format in section 7), at most about 18 rows, with a one-line `note` each.

**Step D: I run `cut_clips.py cuts.csv`** and send back any errors or a new contact sheet of the results; you fix the numbers.

If I use Copilot in VS Code, I will paste your CSV into it; keep the CSV valid.

## 6. Script 1: make timestamped contact sheets (needs Python 3 and ffmpeg)
Save as `make_sheets.py` in the clips folder, run `python3 make_sheets.py .` Output: `work/sheets/<clip>_01.jpg` (each sheet covers 40 s, 5x4 frames, one every 2 s) and `work/clips_info.txt` (resolution, duration, size; paste that text to you too). If `drawtext` fails on Windows, add a `fontfile` option pointing to a .ttf.
```python
#!/usr/bin/env python3
"""Make timestamped contact sheets: one frame every 2 s, 5x4 tiles (= 40 s) per sheet image."""
import subprocess, sys, pathlib, glob
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out = pathlib.Path("work/sheets"); out.mkdir(parents=True, exist_ok=True)
info = open("work/clips_info.txt", "w", encoding="utf-8")
for f in sorted(src.glob("*.mp4")):
    p = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries",
        "stream=width,height:format=duration,size","-of","csv=p=0",str(f)],capture_output=True,text=True)
    info.write(f"{f.name}: {p.stdout.strip().replace(chr(10),' | ')}\n")
    vf = ("fps=1/2,scale=320:-2,"
          "drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.7,"
          f"drawtext=text='{f.stem}':x=4:y=h-24:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.7,"
          "tile=5x4")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(f),"-vf",vf,"-an",
                    "-q:v","4",str(out/f"{f.stem}_%02d.jpg")])
    print("done", f.name)
info.close()
```

## 7. Script 2 and the cut list format
Save as `cut_clips.py`; run `python3 cut_clips.py cuts.csv . work/cut`.
`crop` is `x:y:w:h` as **fractions of the frame**, or `-` for none. Examples:
- logo in the **top-right corner** (roughly top 10%, right 12%): `0:0.10:0.88:0.90`
- logo in the **bottom-left**: `0.12:0:0.88:0.90`
- bottom ticker bar (bottom 15%): `0:0:1:0.85`
The result is scaled back up to 1920x1080 (so a crop zooms in slightly; keep crops under about 15% when possible).
```csv
out_name,clip,start,end,crop,note
scene_hook_1,00_cinematic_sunrise_boats.mp4,2,10,-,clean dawn boats
scene_match_1,04_bd_fish_auction.mp4,12,22,0:0.10:0.88:0.90,logo top-right cropped
```
```python
#!/usr/bin/env python3
"""Run a cut list. Usage: python3 cut_clips.py cuts.csv [source_dir] [out_dir]
CSV columns: out_name,clip,start,end,crop,note
  start/end = seconds (e.g. 4.5) or mm:ss ;  crop = x:y:w:h as FRACTIONS of the frame, e.g. 0:0:0.9:1  (use - for none)
  crop example: remove a logo in the top-right corner -> 0:0.08:0.92:0.92 (keeps left 92% width, bottom 92% height)
Output: 1920x1080, 30 fps, no audio, H.264, small files."""
import csv, subprocess, sys, pathlib
cuts = sys.argv[1]; src = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else ".")
out = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else "work/cut"); out.mkdir(parents=True, exist_ok=True)
def secs(v):
    v = v.strip()
    if ":" in v:
        m, s = v.split(":"); return int(m) * 60 + float(s)
    return float(v)
for row in csv.DictReader(l for l in open(cuts, encoding="utf-8") if l.strip() and not l.startswith("#")):
    s, e = secs(row["start"]), secs(row["end"])
    vf = []
    c = row.get("crop", "-").strip()
    if c and c != "-":
        x, y, w, h = c.split(":")
        vf.append(f"crop=iw*{w}:ih*{h}:iw*{x}:ih*{y}")
    vf.append("scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30")
    dst = out / f"{row['out_name'].strip()}.mp4"
    cmd = ["ffmpeg","-y","-loglevel","error","-ss",str(s),"-i",str(src/row["clip"].strip()),"-t",str(e-s),
           "-vf",",".join(vf),"-an","-c:v","libx264","-crf","24","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(("OK   " if r.returncode == 0 else "FAIL ") + dst.name, r.stderr.strip()[:200])
```
Rows beginning with `#` are skipped. Output is muted, 30 fps, H.264, small files.

## 8. Quality checklist you apply to every segment
- No readable channel name, logo, ticker, subtitle burn-in, watermark or foreign QR code in the final cropped frame.
- Stable footage (no violent shaking), at least 5 seconds of continuous usable action.
- Brightness is fine: it will be dimmed to about 30%, so dark or washed-out clips are still usable but pure black is not.
- Not misleading: do not use footage that clearly shows another country or an unrelated industry.
- Variety: do not use the same shot in two slots.

## 9. Output you deliver at the end
1. `cuts.csv` (final).
2. A table: slot, source clip, start-end, crop, remaining risk (for example "faint watermark top-right").
3. A short list of slots with **no good footage**, with a suggestion (free stock from Pexels or Pixabay, check each licence).
4. One line per clip that is dropped, with the reason.

## 10. Rules
- Do not ask me to upload the full videos. Images only.
- Keep replies short and structured; I may be short on message limits.
- Disclosure reminder: I will note in my README that backdrop footage comes from Bangladeshi news channels and stock sources.
