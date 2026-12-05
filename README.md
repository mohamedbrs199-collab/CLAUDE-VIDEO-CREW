# CLAUDE-VIDEO-CREW

A structured video-production skill pack for Claude Code: creative direction, scripting, storyboards, editing plans, multilingual voiceover and typography, element motion, camera moves, transitions, audio cue planning, sound, color, and quality control.

## Claude Code skills
The automatically discoverable skills are in `.claude/skills/<skill-name>/SKILL.md`. Each has YAML frontmatter with a unique `name` and a concise `description`.

Included skills:
- creative-director
- pro-editor
- voiceover-localization
- typography-motion
- sound-color-qc
- element-motion
- camera-transitions-audio-sync

The top-level `CLAUDE.md` contains project-wide instructions. The older `skills/` folder is retained as reference/source copies; Claude Code should discover the canonical skill files under `.claude/skills/`.

## Tools
The `tools/` folder contains small Python/FFmpeg helpers for inspecting media, cutting clips, concatenating clips, and replacing an audio track. They are basic utilities, not a full non-linear editor.

## Install
1. Clone this repository.
2. Open the repository folder as the project in Claude Code.
3. Confirm Claude Code sees `CLAUDE.md` and the `.claude/skills/` folder.
4. Start a new Claude Code session in that project. If skills do not appear, run the client's supported skill listing/help command or ask Claude Code to inspect `.claude/skills/`.
5. Test one skill with a small task before attempting a full video workflow.

## Important limitations
This repository does not add Claude tokens, API credits, paid service balance, or bypass usage limits. Voice generation requires a separate TTS engine or recorded audio. Automatic beat detection and actual per-layer keyframe rendering require compatible tools and media files.

See [INSTALL.md](INSTALL.md) for platform setup and [tools/README.md](tools/README.md) for helper commands.
