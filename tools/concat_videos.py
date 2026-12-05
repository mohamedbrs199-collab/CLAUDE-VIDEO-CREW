#!/usr/bin/env python3
"""Normalize and concatenate video clips in the order supplied."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--fps", type=int, default=30)
    args = parser.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        parser.error("Both ffmpeg and ffprobe must be installed and available on PATH.")
    for path in args.inputs:
        if not path.is_file():
            parser.error(f"Input file not found: {path}")
        if path.resolve() == args.output.resolve():
            parser.error("Output path must not be one of the input files.")
    if args.output.exists():
        parser.error(f"Output already exists; refusing to overwrite: {args.output}")
    if min(args.width, args.height, args.fps) <= 0:
        parser.error("Width, height, and fps must be positive integers.")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="claude-video-crew-") as temp_name:
        temp = Path(temp_name)
        normalized: list[Path] = []
        for index, source in enumerate(args.inputs):
            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-select_streams", "a:0",
                 "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(source)],
                capture_output=True, text=True, check=True
            )
            has_audio = bool(probe.stdout.strip())
            target = temp / f"clip_{index:04d}.mp4"
            vf = (
                f"scale={args.width}:{args.height}:force_original_aspect_ratio=decrease,"
                f"pad={args.width}:{args.height}:(ow-iw)/2:(oh-ih)/2,"
                f"fps={args.fps},format=yuv420p"
            )
            cmd = ["ffmpeg", "-hide_banner", "-y", "-i", str(source)]
            if not has_audio:
                cmd += ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]
            cmd += ["-map", "0:v:0"]
            cmd += ["-map", "0:a:0" if has_audio else "1:a:0"]
            cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                    "-shortest", "-movflags", "+faststart", str(target)]
            run(cmd)
            normalized.append(target)

        list_file = temp / "concat.txt"
        list_file.write_text(
            "".join(f"file '{p.as_posix()}'\n" for p in normalized),
            encoding="utf-8"
        )
        run([
            "ffmpeg", "-hide_banner", "-n", "-f", "concat", "-safe", "0",
            "-i", str(list_file), "-c", "copy", "-movflags", "+faststart", str(args.output)
        ])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
