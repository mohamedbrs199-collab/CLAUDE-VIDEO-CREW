# Installation

## Requirements
- Python 3.10 or newer
- FFmpeg and FFprobe installed and available on PATH
- Git (optional, for cloning)
- Claude Code for the repository instruction/skill workflow. Claude Desktop support depends on the Desktop version and whether local files or skills are enabled in that installation.

## Windows 10/11
1. Install Python 3.10+ from the official Python website. During setup, enable **Add Python to PATH**.
2. Install FFmpeg using a trusted Windows package source or the official FFmpeg download page.
3. Add the FFmpeg `bin` directory to the Windows PATH.
4. Open a new PowerShell window.
5. Verify:
   ```powershell
   py --version
   ffmpeg -version
   ffprobe -version
   ```
6. Clone the repository:
   ```powershell
   git clone https://github.com/mohamedbrs199-collab/CLAUDE-VIDEO-CREW.git
   cd CLAUDE-VIDEO-CREW
   ```
7. Run a helper, for example:
   ```powershell
   py .\tools\media_info.py "C:\Videos\sample.mp4"
   ```

## macOS
Install Python 3.10+ and FFmpeg using a trusted package manager, then verify `python3 --version`, `ffmpeg -version`, and `ffprobe -version`. Clone the repository and run scripts with `python3`.

## Linux
Install Python 3.10+ and FFmpeg from your distribution's trusted repositories. Verify the same commands, clone the repository, and run scripts with `python3`.

## Using the skills
- Keep `CLAUDE.md` at the repository root so Claude Code can use the project instructions.
- Skill files are stored in `skills/<skill-name>/SKILL.md`. Use them as task-specific production playbooks. If your Claude client does not automatically discover this layout, open the relevant SKILL.md and provide it as context.
- Do not assume that connecting GitHub alone gives Claude access to local video files. The files must be available through the client's supported file or tool workflow.

## Safety
- Work on copies of source media.
- Check available disk space before rendering large files.
- Do not publish private footage, faces, voices, or personal information without permission.
