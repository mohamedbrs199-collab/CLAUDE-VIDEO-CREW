# CLAUDE-VIDEO-CREW

A structured AI video-production workflow for Claude: creative direction, scripting, storyboards, edit planning, voiceover localization, multilingual typography, element animation, camera movement, transitions, audio synchronization, sound, color, and quality control.

## What is included
- `CLAUDE.md`: project-wide production rules and workflow.
- `skills/`: focused playbooks for creative direction, editing, localization, motion typography, element movement/zoom, camera moves/transitions/audio sync, and finishing.
- `tools/`: small Python/FFmpeg helpers for media inspection, cutting, concatenation, and audio replacement.
- `workflows/`: repeatable production checklists, starting with short-form Reels.

## Motion, camera, and sync
The guidance covers layer animation, zoom-in/zoom-out, push-ins and pull-outs, pans, tilts, dolly/truck moves, arcs/orbits, transition selection, and a timeline cue map for music beats, dialogue, pauses, and sound effects. Beat timestamps and BPM must come from the actual audio or reliable supplied metadata; Claude must not invent them. Each move includes timing, easing, focal point, and a reason.

Actual camera effects, transitions, beat detection, and per-layer animation depend on a video editor or renderer that supports them. The included FFmpeg helpers are basic utilities, not a full motion-graphics editor or automatic beat-sync system.

## Quick start
1. Read [INSTALL.md](INSTALL.md).
2. Open this repository as the project context in a supported Claude Code workflow.
3. Give Claude a brief: topic, audience, platform, duration, language, aspect ratio, and available media/audio.
4. Ask for a scene-by-scene plan and audio cue map before editing.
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
