"""Build a silent, compact preview from an authorized local project recording."""
import argparse
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--start", type=float, default=0.0)
parser.add_argument("--seconds", type=float, default=7.0)
args = parser.parse_args()
if args.start < 0 or not 5 <= args.seconds <= 8:
    parser.error("start must be nonnegative and preview duration must be 5–8 seconds")
if not args.source.is_file() or args.output.exists() or args.output.suffix.lower() != ".mp4":
    parser.error("provide an existing local source and a new .mp4 output")
args.output.parent.mkdir(parents=True, exist_ok=True)
temporary = args.output.with_suffix(".tmp.mp4")
if temporary.exists():
    parser.error("temporary output exists; remove it manually before retrying")
try:
    subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
        "-ss", str(args.start), "-i", str(args.source), "-t", str(args.seconds),
        "-map", "0:v:0", "-an", "-sn", "-dn",
        "-vf", "scale=w='min(960,iw)':h='min(540,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2,fps=24",
        "-c:v", "libx264", "-preset", "medium", "-crf", "24",
        "-maxrate", "1200k", "-bufsize", "2400k", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(temporary)
    ], check=True)
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(temporary)
    ]))
    streams = probe["streams"]
    duration = float(probe["format"]["duration"])
    if len(streams) != 1 or streams[0]["codec_type"] != "video":
        raise ValueError("Preview must have exactly one video stream and no audio")
    if abs(duration - args.seconds) > .25:
        raise ValueError(f"Unexpected duration: {duration:.2f}s; choose an earlier start")
    size = temporary.stat().st_size
    if size > 1_500_000:
        raise ValueError(f"Preview exceeded the 1.5 MB budget: {size} bytes")
    temporary.replace(args.output)
    print(f"{args.output}: {duration:.2f}s, {streams[0]['width']}x{streams[0]['height']}, {size:,} bytes, no audio")
finally:
    if temporary.exists():
        temporary.unlink()
