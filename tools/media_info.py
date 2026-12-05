#!/usr/bin/env python3
"""Print technical metadata for a media file using ffprobe."""
from __future__ import annotations
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input file not found: {args.input}")
    if not shutil.which("ffprobe"):
        parser.error("ffprobe was not found on PATH. Install FFmpeg first.")
    cmd = [
        "ffprobe", "-v", "error", "-show_format", "-show_streams",
        "-of", "json", str(args.input)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        print(result.stderr.strip() or "ffprobe failed", file=sys.stderr)
        return result.returncode
    data = json.loads(result.stdout)
    fmt = data.get("format", {})
    print(f"File: {args.input}")
    print(f"Format: {fmt.get('format_name', 'unknown')}")
    print(f"Duration: {fmt.get('duration', 'unknown')} seconds")
    print(f"Size: {fmt.get('size', 'unknown')} bytes")
    for index, stream in enumerate(data.get("streams", []), start=1):
        kind = stream.get("codec_type", "unknown")
        codec = stream.get("codec_name", "unknown")
        print(f"Stream {index}: {kind} / {codec}")
        if kind == "video":
            print(f"  Resolution: {stream.get('width')}x{stream.get('height')}")
            print(f"  Frame rate: {stream.get('avg_frame_rate', 'unknown')}")
        elif kind == "audio":
            print(f"  Sample rate: {stream.get('sample_rate', 'unknown')} Hz")
            print(f"  Channels: {stream.get('channels', 'unknown')}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
