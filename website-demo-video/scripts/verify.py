"""Check a narrated MP4 and sidecar SRT locally. Requires ffmpeg and ffprobe."""
import argparse
import json
import re
import subprocess
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("video", type=Path)
p.add_argument("srt", type=Path)
args = p.parse_args()
for path in (args.video, args.srt):
    if not path.is_file():
        p.exit(1, f"找不到输入文件：{path}\n")
probe = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", args.video
]))
streams = probe["streams"]
v = next((s for s in streams if s["codec_type"] == "video"), None)
if not v or not any(s["codec_type"] == "audio" for s in streams):
    p.exit(1, "需要视频轨和旁白音轨\n")
duration = float(v.get("duration") or probe["format"]["duration"])


def seconds(s):
    h, m, sec, ms = map(int, re.split(r"[:,]", s))
    if m >= 60 or sec >= 60:
        raise ValueError("无效的 SRT 时间码")
    return h*3600 + m*60 + sec + ms/1000


last = 0
for number, block in enumerate(re.split(r"\n\s*\n", args.srt.read_text(encoding="utf-8-sig").strip()), 1):
    lines = block.splitlines()
    tc = r"(\d{2,}:\d{2}:\d{2},\d{3})"
    match = re.fullmatch(tc + r"\s+-->\s+" + tc, lines[1]) if len(lines) >= 3 else None
    if not match or not lines[0].isdigit() or not "".join(lines[2:]).strip():
        p.exit(1, f"字幕块 {number} 格式错误\n")
    start, end = map(seconds, match.groups())
    if start < last or end <= start or end > duration + .001:
        p.exit(1, f"字幕块 {number} 重叠、倒序或超出视频时长\n")
    last = end
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", args.video,
                "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"], check=True)
print(f"完整解码通过：{v['width']}×{v['height']}，{duration:.3f}s，{number} 段字幕")
