#!/usr/bin/env python3
"""Replace a video's audio with an external audio file."""
from __future__ import annotations
import argparse
import shutil
import subprocess
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("audio", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--offset", type=float, default=0.0,
                        help="Delay the new audio in seconds (must be >= 0)")
    parser.add_argument("--audio-bitrate", default="192k")
    args = parser.parse_args()
    if not args.video.is_file():
        parser.error(f"Video file not found: {args.video}")
    if not args.audio.is_file():
        parser.error(f"Audio file not found: {args.audio}")
    if args.offset < 0:
        parser.error("--offset must be >= 0")
    if args.output.exists():
        parser.error(f"Output already exists; refusing to overwrite: {args.output}")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        parser.error("Both ffmpeg and ffprobe must be installed and available on PATH.")

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(args.video)],
        capture_output=True, text=True, check=True
    )
    duration = float(probe.stdout.strip())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-hide_banner", "-n", "-i", str(args.video)]
    if args.offset:
        cmd += ["-itsoffset", str(args.offset)]
    cmd += ["-i", str(args.audio), "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "aac", "-b:a", args.audio_bitrate,
            "-af", "apad", "-t", str(duration), "-movflags", "+faststart", str(args.output)]
    result = subprocess.run(cmd)
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
