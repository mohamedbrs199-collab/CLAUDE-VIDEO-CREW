# CLAUDE-VIDEO-CREW

A structured AI video-production workflow for Claude: creative direction, scripting, storyboards, edit planning, voiceover localization, multilingual typography, element animation, zoom effects, sound, color, and quality control.

## What is included
- `CLAUDE.md`: project-wide production rules and workflow.
- `skills/`: focused playbooks for creative direction, editing, localization, motion typography, element movement/zoom, and finishing.
- `tools/`: small Python/FFmpeg helpers for media inspection, cutting, concatenation, and audio replacement.
- `workflows/`: repeatable production checklists, starting with short-form Reels.

## Motion and zoom
The motion-design guidance covers animated position, scale, rotation, opacity, path movement, parallax, reveals, and controlled zoom-in/zoom-out. It provides timing, easing, focal-point, and anti-overuse rules. Actual per-element animation depends on using a video editor or renderer with layered keyframes; the included FFmpeg helpers are not a full motion-graphics editor.

## Quick start
1. Read [INSTALL.md](INSTALL.md).
2. Open this repository as the project context in a supported Claude Code workflow.
3. Give Claude a brief: topic, audience, platform, duration, language, aspect ratio, and available media.
4. Ask for a scene-by-scene plan before editing.
5. Use the scripts in `tools/` for supported basic operations and inspect every output.

## Important limitations
This repository does **not** add Claude tokens, API credits, or paid service balance, and it does not bypass usage limits. It is a set of instructions, workflows, and local FFmpeg helper scripts. It is not a full replacement for Premiere Pro, DaVinci Resolve, or CapCut. Voice generation requires a separate TTS engine or recorded voice.

## Language support
The workflow explicitly covers Arabic RTL, French LTR, and English LTR, including proofreading, mixed-language text, font choice, subtitle layout, and preview checks.

## Repository structure
```text
CLAUDE-VIDEO-CREW/
├── CLAUDE.md
├── INSTALL.md
├── tools/
├── skills/
└── workflows/
```

See [tools/README.md](tools/README.md) for command examples.
