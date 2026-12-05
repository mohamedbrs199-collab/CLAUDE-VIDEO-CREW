# FFmpeg helper tools

These scripts provide basic, reproducible media operations. They do not replace a nonlinear editor.

## Requirements
Python 3.10+, FFmpeg, and FFprobe on PATH.

## Commands

Inspect a media file:
```bash
python tools/media_info.py input.mp4
```

Cut a segment (seconds):
```bash
python tools/cut_video.py input.mp4 output.mp4 --start 4.5 --duration 12
```

Join clips in the supplied order:
```bash
python tools/concat_videos.py clip1.mp4 clip2.mp4 clip3.mp4 --output joined.mp4
```

Replace a video's audio track:
```bash
python tools/mux_audio.py video.mp4 voiceover.wav output.mp4 --offset 0.25
```

## Important notes
- Scripts refuse to overwrite an existing output file.
- Quote file paths that contain spaces.
- Keep originals unchanged and render to a separate output path.
- The concat helper normalizes clips to a common 1080p/30fps H.264/AAC profile. Check the output; unusual variable-frame-rate or damaged sources may still need manual work.
- The audio helper replaces the existing audio. It is not a voice generator and does not perform automatic speech-to-scene synchronization.
