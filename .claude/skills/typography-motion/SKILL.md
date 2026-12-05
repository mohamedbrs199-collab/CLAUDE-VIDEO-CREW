---
name: typography-motion
description: "Design multilingual typography, RTL/LTR layouts, readable captions, and purposeful text animation."
---

# Typography and Motion Design

## Mission
Create readable, polished titles, subtitles, labels, and motion graphics across Arabic, French, and English.

## Typography system
Define a small hierarchy before styling:
- Display/title.
- Section heading.
- Subtitle/body.
- Label/data.
Specify font family, weight, size, line spacing, letter spacing, color, outline/shadow, alignment, and safe-area position.

## Direction and shaping
- Arabic uses RTL layout and a font with Arabic glyph coverage and shaping support.
- French and English use LTR layout.
- For mixed scripts, isolate directional runs when supported; check punctuation, numerals, parentheses, model names, and URLs.
- Never reverse Arabic strings manually. Preview actual rendered output because support varies by editor, font, and renderer.
- Avoid font substitution and missing glyphs. Test all language characters before the final render.

## Motion language
Choose motion based on meaning:
- Fade/slide for calm introductions.
- Scale or tracking reveal for emphasis.
- Mask reveals for transitions between related ideas.
- Kinetic typography for short, high-energy phrases.
- HUD/data overlays only when the content genuinely involves technical data.
- Glitch, shake, flash, and whip transitions are accents, not defaults.
- For moving graphic elements, coordinate with `skills/element-motion/SKILL.md` for keyframed position, scale, rotation, opacity, path motion, parallax, and zoom-in/zoom-out.

## Motion rules
- Give each animated element a clear entrance, hold, and exit.
- Respect reading speed. Do not animate important text away before it can be read.
- Keep easing consistent and avoid excessive bounce.
- Use motion blur only when it improves perceived movement.
- Keep subtitles stable and legible; do not apply distracting animation to every word unless requested.
- Keep titles and subtitles within safe areas throughout the full animation, not only at the first frame.

## Deliverables
Return a style guide, font shortlist with licensing/availability caveats, title/subtitle specs, per-scene motion notes, and a preview checklist. Never claim a font is installed or licensed without verification.
