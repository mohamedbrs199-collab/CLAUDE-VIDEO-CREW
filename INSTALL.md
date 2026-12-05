# Installation

## Requirements
- Claude Code (for automatic project skill discovery)
- Python 3.10+ for the helper scripts
- FFmpeg and FFprobe installed and available on PATH
- Git (for cloning)

## Windows 10/11
1. Install Python 3.10+ from the official Python website. During setup, enable **Add Python to PATH**.
2. Install FFmpeg from a trusted source and add its `bin` directory to PATH.
3. Open a new PowerShell window and verify:
   ```powershell
   py --version
   ffmpeg -version
   ffprobe -version
   ```
4. Clone the repository:
   ```powershell
   git clone https://github.com/mohamedbrs199-collab/CLAUDE-VIDEO-CREW.git
   cd CLAUDE-VIDEO-CREW
   ```
5. Open this folder as the project/workspace in Claude Code.
6. Start a new Claude Code session from this repository folder. Claude Code project skills are located at `.claude/skills/<skill-name>/SKILL.md`.
7. Ask Claude Code to list the project skills and test one, for example: "Use the creative-director skill to create a 30-second Reel brief."

## macOS and Linux
Install Git, Python 3.10+, and FFmpeg using trusted sources. Clone the repository, open its root folder in Claude Code, and start a new session from that project.

## Skill format
Each discoverable skill must be located at:
```text
.claude/skills/<skill-name>/SKILL.md
```
Each SKILL.md begins with YAML frontmatter:
```yaml
---
name: skill-name
description: "A short description of when to use this skill."
---
```
The repository retains a legacy `skills/` folder for reference. Claude Code discovery uses the canonical `.claude/skills/` paths.

## Other Claude clients
Do not assume Claude Desktop, Claude.ai, or a GitHub connector automatically imports a repository as Claude Code skills. Their setup and supported integrations differ. If your client cannot discover project skills, provide the relevant SKILL.md as context or use the supported import method for that client.

## Safety
- Work on copies of source media.
- Check available disk space before rendering large files.
- Do not publish private footage, faces, voices, or personal information without permission.
