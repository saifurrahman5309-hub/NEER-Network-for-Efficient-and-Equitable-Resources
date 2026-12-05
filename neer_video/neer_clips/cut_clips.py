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
