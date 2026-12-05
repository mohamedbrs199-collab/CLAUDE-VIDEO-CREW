#!/usr/bin/env python3
"""Cut a video segment without modifying the source file."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--start", type=float, required=True, help="Start time in seconds")
    parser.add_argument("--duration", type=float, required=True, help="Segment duration in seconds")
    parser.add_argument("--crf", type=int, default=20, help="H.264 quality (lower is higher quality)")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input file not found: {args.input}")
    if args.start < 0 or args.duration <= 0:
        parser.error("--start must be >= 0 and --duration must be > 0")
    if not 0 <= args.crf <= 51:
        parser.error("--crf must be between 0 and 51")
    if args.output.exists():
        parser.error(f"Output already exists; refusing to overwrite: {args.output}")
    if not shutil.which("ffmpeg"):
        parser.error("ffmpeg was not found on PATH. Install FFmpeg first.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-hide_banner", "-n", "-ss", str(args.start), "-i", str(args.input),
        "-t", str(args.duration), "-map", "0:v:0", "-map", "0:a?",
        "-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(args.output)
    ]
    result = subprocess.run(cmd)
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
