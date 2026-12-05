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
